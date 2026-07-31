import requests

class APIClient:
    """A simple API client — similar to how you'd organize a Postman collection."""
    
    def __init__(self, base_url, headers=None):
        self.base_url = base_url.rstrip("/")
        self.default_headers = headers or {}
    
    def _request(self, method, path, **kwargs):
        """Make a request and return a formatted result."""
        url = f"{self.base_url}{path}"
        
        # Merge default headers with any request-specific headers
        headers = {**self.default_headers, **kwargs.pop("headers", {})}
        
        response = requests.request(method, url, headers=headers, **kwargs)
        
        return {
            "status": response.status_code,
            "reason": response.reason,
            "time_ms": response.elapsed.total_seconds() * 1000,
            "data": response.json() if response.text else None,
            "headers": dict(response.headers),
        }
    
    def get(self, path, **kwargs):
        return self._request("GET", path, **kwargs)
    
    def post(self, path, **kwargs):
        return self._request("POST", path, **kwargs)
    
    def put(self, path, **kwargs):
        return self._request("PUT", path, **kwargs)
    
    def patch(self, path, **kwargs):
        return self._request("PATCH", path, **kwargs)
    
    def delete(self, path, **kwargs):
        return self._request("DELETE", path, **kwargs)

# Create a client for JSONPlaceholder
api = APIClient("https://jsonplaceholder.typicode.com")

class JSONPlaceholderClient(APIClient):
    def __init__(self):
        super().__init__("https://jsonplaceholder.typicode.com")
    
    def get_user(self, user_id):
        """Get a specific user's profile."""
        return self.get(f"/users/{user_id}")
    
    def get_user_posts(self, user_id):
        """Get all posts by a specific user."""
        return self.get(f"/users/{user_id}/posts")
    
    def create_post(self, user_id, title, body):
        """Create a new post for a user."""
        return self.post(
            "/posts",
            json={
                "userId": user_id,
                "title": title,
                "body": body,
            },
        )
    
    def search_posts(self, query):
        """Search posts by title (client-side filtering)."""
        result = self.get("/posts")
        posts = result.get("data") or []
        query_lower = query.lower()

        filtered_posts = [
            post for post in posts if query_lower in post.get("title", "").lower()
        ]

        result["data"] = filtered_posts
        return result


if __name__ == "__main__":
    client = JSONPlaceholderClient()

    # 1. Get user 5's profile and print name + city.
    user_result = client.get_user(5)
    user_data = user_result.get("data") or {}
    print("1) User 5 Profile")
    print(f"Name: {user_data.get('name')}")
    print(f"City: {user_data.get('address', {}).get('city')}")

    # 2. Get user 5's posts and print post count.
    posts_result = client.get_user_posts(5)
    user_posts = posts_result.get("data") or []
    print("\n2) User 5 Post Count")
    print(f"Count: {len(user_posts)}")

    # 3. Create a post and print returned ID.
    new_post_result = client.create_post(
        5,
        "API client assignment test",
        "This post was created by JSONPlaceholderClient.",
    )
    new_post_data = new_post_result.get("data") or {}
    print("\n3) Create Post")
    print(f"Returned ID: {new_post_data.get('id')}")

    # 4. Search post titles for 'qui' and print match count.
    search_result = client.search_posts("qui")
    matched_posts = search_result.get("data") or []
    print("\n4) Search Posts")
    print(f"Matches for 'qui': {len(matched_posts)}")