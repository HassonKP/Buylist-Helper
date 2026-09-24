#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Shopify Admin GraphQL API Interface"""

import requests
from typing import Dict, List, Optional
import time
import os
from dotenv import load_dotenv

load_dotenv()


class ShopifyAPI:
    """
    Shopify Admin GraphQL API Interface
    
    Handles product searches and inventory tracking using GraphQL.
    More efficient than REST API - fewer requests for same data.
    """
    
    def __init__(self, store_domain: str = None, access_token: str = None):
        """
        Initialize Shopify GraphQL API connection
        
        Args:
            store_domain: Shopify store domain (e.g., "mystore.myshopify.com")
                         Defaults to SHOPIFY_STORE_DOMAIN env var
            access_token: Admin API access token
                         Defaults to SHOPIFY_ADMIN_API_ACCESS_TOKEN env var
        """
        self.store_domain = store_domain or os.getenv(
            "SHOPIFY_STORE_DOMAIN"
        )
        self.access_token = access_token or os.getenv(
            "SHOPIFY_ADMIN_API_ACCESS_TOKEN"
        )
        self.api_version = "2026-01"
        
        # Construct GraphQL endpoint
        self.graphql_url = (
            f"https://{self.store_domain}/admin/api/"
            f"{self.api_version}/graphql.json"
        )
        
        self.headers = {
            "Content-Type": "application/json",
            "X-Shopify-Access-Token": self.access_token,
        }

        # Rate limiting config (env-overridable)
        self.min_delay_seconds = self._get_env_float(
            "SHOPIFY_MIN_REQUEST_DELAY_SECONDS",
            0.3,
            min_value=0.05
        )
        self.max_retry_attempts = self._get_env_int(
            "SHOPIFY_MAX_RETRY_ATTEMPTS",
            3,
            min_value=1
        )
        self.retry_backoff_seconds = self._get_env_float(
            "SHOPIFY_RETRY_BACKOFF_SECONDS",
            0.5,
            min_value=0.1
        )
        
        # Request tracking
        self.request_count = 0
        self.last_request_time = None

    @staticmethod
    def _get_env_float(name: str, default: float, min_value: float) -> float:
        """Read an environment float with sane fallback and lower bound."""
        raw = os.getenv(name)
        if raw is None:
            return default
        try:
            value = float(raw)
            return max(min_value, value)
        except ValueError:
            return default

    @staticmethod
    def _get_env_int(name: str, default: int, min_value: int) -> int:
        """Read an environment integer with sane fallback and lower bound."""
        raw = os.getenv(name)
        if raw is None:
            return default
        try:
            value = int(raw)
            return max(min_value, value)
        except ValueError:
            return default
    
    def _apply_rate_limiting(self):
        """
        Apply rate limiting between GraphQL requests
        
        Defaults to ~3.3 requests/second, configurable via env.
        """
        if self.last_request_time:
            elapsed = time.time() - self.last_request_time
            min_delay = self.min_delay_seconds
            
            if elapsed < min_delay:
                time.sleep(min_delay - elapsed)
        
        self.last_request_time = time.time()
        self.request_count += 1
    
    def _call_graphql(self, query: str, variables: Dict = None) -> Dict:
        """
        Execute a GraphQL query against Shopify Admin API
        
        Args:
            query: GraphQL query string
            variables: Variables for the GraphQL query (optional)
        
        Returns:
            Response data dictionary
        
        Raises:
            RuntimeError: If GraphQL returns errors
            requests.RequestException: If HTTP request fails
        """
        payload = {
            "query": query,
            "variables": variables or {},
        }

        for attempt in range(self.max_retry_attempts):
            self._apply_rate_limiting()

            response = requests.post(
                self.graphql_url,
                json=payload,
                headers=self.headers,
                timeout=30
            )

            if response.status_code == 429:
                backoff = self.retry_backoff_seconds * (2 ** attempt)
                time.sleep(backoff)
                continue

            response.raise_for_status()
            data = response.json()

            # Check for GraphQL-level errors (still HTTP 200)
            if "errors" in data:
                raise RuntimeError(
                    f"GraphQL errors: {data['errors']}"
                )

            return data.get("data", {})

        raise RuntimeError(
            "Shopify rate limited the request repeatedly (HTTP 429). "
            "Try again shortly or increase delay settings."
        )
    
    def test_connection(self) -> bool:
        """
        Test the Shopify API connection
        
        Returns:
            True if connection successful, False otherwise
        """
        try:
            query = """
            query {
              shop {
                name
              }
            }
            """
            result = self._call_graphql(query)
            shop_name = result.get("shop", {}).get("name")
            print(f"[OK] Connected to Shopify store: {shop_name}")
            return True
        except Exception as e:
            print(f"[ERROR] Connection failed: {e}")
            return False
    
    def search_product_by_title(self, title: str) -> Optional[Dict]:
        """
        Search for products by title
        
        Args:
            title: Product title to search for
        
        Returns:
            First matching product data or None
        """
        try:
            query = """
            query SearchProducts($query: String!) {
              products(first: 1, query: $query) {
                edges {
                  node {
                    id
                    title
                    variants(first: 10) {
                      edges {
                        node {
                          id
                          title
                          inventoryItem {
                            id
                          }
                        }
                      }
                    }
                  }
                }
              }
            }
            """
            variables = {"query": f"title:{title}"}
            
            data = self._call_graphql(query, variables)
            products = data.get("products", {}).get("edges", [])
            
            if products:
                return products[0]["node"]
            
            return None
        
        except Exception as e:
            print(f"Error searching product: {e}")
            return None
    
    def get_inventory_by_location(
        self, 
        inventory_item_id: str, 
        max_locations: int = 10
    ) -> Optional[Dict]:
        """
        Get inventory levels for an inventory item by location
        
        Args:
            inventory_item_id: GraphQL ID of inventory item 
                              (e.g., "gid://shopify/InventoryItem/12345")
            max_locations: Maximum number of locations to fetch
        
        Returns:
            Dictionary with inventory levels by location
        """
        try:
            query = """
            query GetInventoryByLocation(
              $id: ID!, 
              $firstLocations: Int!
            ) {
              inventoryItem(id: $id) {
                id
                inventoryLevels(first: $firstLocations) {
                  edges {
                    node {
                      location {
                        id
                      }
                      quantities(names: ["available"]) {
                        name
                        quantity
                      }
                    }
                  }
                }
              }
            }
            """
            variables = {
                "id": inventory_item_id,
                "firstLocations": max_locations,
            }
            
            data = self._call_graphql(query, variables)
            return data.get("inventoryItem")
        
        except Exception as e:
            print(f"Error fetching inventory by location: {e}")
            return None
    
    def get_inventory_summary(
        self, 
        product_title: str
    ) -> Optional[Dict]:
        """
        Get complete inventory summary for a product
        
        Args:
            product_title: Product title to lookup
        
        Returns:
            Dictionary with product info, variants, and inventory levels
        """
        try:
            # Step 1: Search for product and get variants
            product = self.search_product_by_title(product_title)
            
            if not product:
                return None
            
            product_data = {
                "product_id": product.get("id"),
                "product_title": product.get("title"),
                "variants": []
            }
            
            # Step 2: For each variant, get inventory by location
            variants = product.get("variants", {}).get("edges", [])
            
            for variant_edge in variants:
                variant = variant_edge.get("node", {})
                inv_item = variant.get("inventoryItem", {})
                inv_item_id = inv_item.get("id")
                
                if not inv_item_id:
                    continue
                
                # Get inventory levels for this item
                inv_levels = self.get_inventory_by_location(
                    inv_item_id, 
                    max_locations=10
                )
                
                if not inv_levels:
                    continue
                
                # Extract location data
                locations = []
                level_edges = inv_levels.get(
                    "inventoryLevels", 
                    {}
                ).get("edges", [])
                
                for level_edge in level_edges:
                    level = level_edge.get("node", {})
                    location = level.get("location", {})
                    quantities = level.get("quantities", [])
                    available_qty = next(
                        (q.get("quantity", 0) for q in quantities 
                         if q.get("name") == "available"),
                        0
                    )
                    
                    locations.append({
                        "id": location.get("id"),
                        "name": location.get("name"),
                        "available": available_qty
                    })
                
                product_data["variants"].append({
                    "id": variant.get("id"),
                    "title": variant.get("title"),
                    "inventory_item_id": inv_item_id,
                    "locations": locations
                })
            
            return product_data
        
        except Exception as e:
            print(f"Error getting inventory summary: {e}")
            return None

    def get_total_inventory_fast(
        self,
        product_title: str
    ) -> Optional[int]:
        """
        Get total inventory using a single GraphQL query.

        This avoids one request per variant/location and is much faster
        for large CSV files.

        Args:
            product_title: Product title to lookup

        Returns:
            Total inventory quantity, or None if product not found/error
        """
        try:
            query = """
            query SearchProductFast($query: String!) {
              products(first: 1, query: $query) {
                edges {
                  node {
                    id
                    title
                    variants(first: 100) {
                      edges {
                        node {
                          id
                          inventoryQuantity
                        }
                      }
                    }
                  }
                }
              }
            }
            """

            variables = {"query": f"title:{product_title}"}
            data = self._call_graphql(query, variables)
            products = data.get("products", {}).get("edges", [])

            if not products:
                return None

            total = 0
            variants = products[0].get("node", {}).get(
                "variants",
                {}
            ).get("edges", [])

            for edge in variants:
                qty = edge.get("node", {}).get("inventoryQuantity")
                if isinstance(qty, int):
                    total += qty

            return total

        except Exception as e:
            print(f"Fast inventory lookup failed for {product_title}: {e}")
            return None

    def get_inventory_snapshot_fast(
        self,
        product_title: str
    ) -> Optional[Dict]:
        """
        Get total inventory and variant-level inventory in one request.

        Args:
            product_title: Product title search string

        Returns:
            {
              "product_title": str,
              "total_inventory": int,
              "variants": [{"title": str, "inventory_quantity": int}]
            }
            or None if product not found/error.
        """
        try:
            query = """
            query SearchProductSnapshot($query: String!) {
              products(first: 1, query: $query) {
                edges {
                  node {
                    id
                    title
                    variants(first: 100) {
                      edges {
                        node {
                          id
                          title
                          inventoryQuantity
                        }
                      }
                    }
                  }
                }
              }
            }
            """

            variables = {"query": f"title:{product_title}"}
            data = self._call_graphql(query, variables)
            products = data.get("products", {}).get("edges", [])

            if not products:
                return None

            node = products[0].get("node", {})
            variant_edges = node.get("variants", {}).get("edges", [])

            variants = []
            total = 0
            for edge in variant_edges:
                variant_node = edge.get("node", {})
                qty = variant_node.get("inventoryQuantity")
                if not isinstance(qty, int):
                    qty = 0

                variants.append({
                    "title": variant_node.get("title", ""),
                    "inventory_quantity": qty,
                })
                total += qty

            return {
                "product_title": node.get("title", ""),
                "total_inventory": total,
                "variants": variants,
            }

        except Exception as e:
            print(f"Fast inventory snapshot failed for {product_title}: {e}")
            return None
    
    def check_bulk_products(
        self, 
        product_list: List[Dict]
    ) -> Dict[str, Dict]:
        """
        Check inventory for multiple products
        
        Args:
            product_list: List of product dictionaries with keys:
                - "name": Product title
                - "csv_quantity": (Optional) Quantity from CSV
        
        Returns:
            Dictionary with inventory data for each product
        """
        results = {}
        
        for product_info in product_list:
            product_name = product_info.get("name", "")
            
            try:
                inventory_data = self.get_inventory_summary(product_name)
                
                if inventory_data:
                    # Sum total inventory across all locations
                    total = 0
                    all_locations = []
                    
                    for variant in inventory_data.get("variants", []):
                        for loc in variant.get("locations", []):
                            # Consolidate by location
                            existing = next(
                                (l for l in all_locations 
                                 if l["name"] == loc["name"]),
                                None
                            )
                            if existing:
                                existing["available"] += loc["available"]
                            else:
                                all_locations.append(loc)
                            
                            total += loc["available"]
                    
                    results[product_name] = {
                        "found": True,
                        "total_inventory": total,
                        "locations": all_locations,
                        "variants": len(
                            inventory_data.get("variants", [])
                        )
                    }
                else:
                    results[product_name] = {
                        "found": False,
                        "total_inventory": 0,
                        "locations": [],
                        "variants": 0
                    }
            
            except Exception as e:
                print(f"Error checking {product_name}: {e}")
                results[product_name] = {
                    "found": False,
                    "total_inventory": 0,
                    "locations": [],
                    "variants": 0,
                    "error": str(e)
                }
        
        return results
    
    def compare_inventory(
        self, 
        csv_data: List[Dict]
    ) -> List[Dict]:
        """
        Compare CSV quantities with Shopify inventory
        
        Args:
            csv_data: List of dictionaries from CSV with keys:
                - "card_name": Card name
                - "csv_quantity": Quantity from CSV
        
        Returns:
            List of inventory comparisons
        """
        discrepancies = []
        
        for row in csv_data:
            card_name = row.get("card_name", "")
            csv_qty = int(row.get("csv_quantity", 0))
            
            # Get Shopify inventory
            inventory_data = self.get_inventory_summary(card_name)
            
            if inventory_data:
                # Sum all variants and locations
                shopify_qty = 0
                for variant in inventory_data.get("variants", []):
                    for loc in variant.get("locations", []):
                        shopify_qty += loc.get("available", 0)
            else:
                shopify_qty = 0
            
            # Check for discrepancies
            discrepancy = csv_qty - shopify_qty
            
            if discrepancy != 0:
                if discrepancy > 0:
                    status = "over_stocked"
                else:
                    status = "under_stocked"
                
                discrepancies.append({
                    "card_name": card_name,
                    "csv_quantity": csv_qty,
                    "shopify_quantity": shopify_qty,
                    "discrepancy": abs(discrepancy),
                    "status": status,
                    "found": inventory_data is not None
                })
        
        return discrepancies
    
    def get_request_count(self) -> int:
        """Get total number of API requests made"""
        return self.request_count
