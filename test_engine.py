import json
from ai_engine import get_recommendation

def load_data():
    with open("data/input_reels.json", "r", encoding="utf-8") as f:
        input_reels = json.load(f)
    with open("data/recommendation_pool.json", "r", encoding="utf-8") as f:
        recommendation_pool = json.load(f)
    return input_reels, recommendation_pool

def run_tests():
    input_reels, recommendation_pool = load_data()

    print("=" * 65)
    print("TEST 1: 1 REEL (Single data point -> Expect Low confidence)")
    print("=" * 65)
    res_1 = get_recommendation(input_reels[:1], recommendation_pool)
    print(json.dumps(res_1, indent=2))

    print("\n" + "=" * 65)
    print("TEST 2: TRAP SCENARIO (4 Reels -> SWE theme, High conf, Creator suggestions)")
    print("=" * 65)
    res_2 = get_recommendation(input_reels[:4], recommendation_pool)
    print(json.dumps(res_2, indent=2))
    assert "suggested_creators" in res_2, "suggested_creators field missing in response"
    assert len(res_2["suggested_creators"]) > 0, "suggested_creators list is empty"

    print("\n" + "=" * 65)
    print("TEST 3: MIXED / UNRELATED SCENARIO (4 Mixed Reels -> Low conf, unclear)")
    print("=" * 65)
    mixed_reels = input_reels[4:]
    res_3 = get_recommendation(mixed_reels, recommendation_pool)
    print(json.dumps(res_3, indent=2))

    print("\n" + "=" * 65)
    print("TEST 4: DIVERSITY GUARD TEST (Call with already_recommended list)")
    print("=" * 65)
    first_rec = res_2.get("recommended_tech_reel")
    print(f"Call 1 recommendation: {first_rec}")
    print(f"Executing Call 2 with already_recommended=['{first_rec}']...")
    res_4 = get_recommendation(input_reels[:4], recommendation_pool, already_recommended=[first_rec])
    second_rec = res_4.get("recommended_tech_reel")
    print(f"Call 2 recommendation: {second_rec}")
    print(f"Recommendation changed for diversity: {first_rec != second_rec}")
    print(json.dumps(res_4, indent=2))

    print("\n" + "=" * 65)
    print("TEST 5: JUDGE PICKS NON-SEQUENTIAL ORDER (Reel 3, then Reel 1, then Reel 4)")
    print("=" * 65)
    non_seq = [input_reels[2], input_reels[0], input_reels[3]]
    res_5 = get_recommendation(non_seq, recommendation_pool)
    print(json.dumps(res_5, indent=2))

if __name__ == "__main__":
    run_tests()
