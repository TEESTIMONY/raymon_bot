climport requests
import asyncio

async def test_dexscreener_api():
    """Test DexScreener API calls"""
    try:
        print("Testing DexScreener trending API...")

        # Test trending endpoint
        url = "https://api.dexscreener.com/latest/dex/trending"
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        pairs = data.get('pairs', [])
        print(f"DexScreener trending API returned {len(pairs)} pairs")

        # Filter for Solana pairs
        solana_pairs = [pair for pair in pairs if pair.get('chainId') == 'solana']
        print(f"Found {len(solana_pairs)} Solana pairs from trending API")

        if solana_pairs:
            print("Sample Solana pair:")
            pair = solana_pairs[0]
            base_token = pair.get('baseToken', {})
            print(f"  Name: {base_token.get('name')}")
            print(f"  Symbol: {base_token.get('symbol')}")
            print(f"  Price: {pair.get('priceUsd')}")
            print(f"  Volume: {pair.get('volume', {}).get('h24')}")

        # Test search endpoint if trending didn't work
        if not solana_pairs:
            print("\nTesting search fallback...")
            popular_tokens = ['BONK', 'RAY', 'ORCA', 'MNGO', 'SAMO']
            all_pairs = []

            for token in popular_tokens[:2]:  # Test first 2
                try:
                    url = "https://api.dexscreener.com/latest/dex/search"
                    params = {
                        'q': token,
                        'chainIds': 'solana',
                        'limit': 5
                    }

                    response = requests.get(url, params=params, timeout=5)
                    response.raise_for_status()

                    data = response.json()
                    token_pairs = data.get('pairs', [])
                    print(f"Search for {token} returned {len(token_pairs)} pairs")
                    all_pairs.extend(token_pairs)
                except Exception as e:
                    print(f"Error searching for {token}: {e}")
                    continue

            solana_pairs = [pair for pair in all_pairs if pair.get('chainId') == 'solana']
            print(f"Total Solana pairs from search: {len(solana_pairs)}")

    except Exception as e:
        print(f"Error testing API: {e}")

if __name__ == '__main__':
    asyncio.run(test_dexscreener_api())
