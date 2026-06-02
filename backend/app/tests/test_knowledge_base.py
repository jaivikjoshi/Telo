def test_add_and_list_knowledge_base_items(client):
    payload = {
        "business_id": "test-business",
        "question": "What are your hours?",
        "answer": "We are open Monday to Friday from 9 to 5.",
        "category": "hours",
        "is_active": True,
    }
    create_response = client.post("/knowledge-base", json=payload)
    list_response = client.get("/knowledge-base", params={"business_id": "test-business"})
    assert create_response.status_code == 201
    assert create_response.json()["question"] == payload["question"]
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1
