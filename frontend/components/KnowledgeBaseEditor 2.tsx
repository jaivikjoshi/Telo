"use client";

import { FormEvent, useState } from "react";
import { Plus, Save, Trash2 } from "lucide-react";
import { api, DEFAULT_BUSINESS_ID, type KnowledgeBaseItem } from "@/lib/api";

export function KnowledgeBaseEditor({ initialItems }: { initialItems: KnowledgeBaseItem[] }) {
  const [items, setItems] = useState(initialItems);
  const [draft, setDraft] = useState({ question: "", answer: "", category: "" });

  async function addItem(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const created = await api.createKnowledgeBaseItem({
      business_id: DEFAULT_BUSINESS_ID,
      question: draft.question,
      answer: draft.answer,
      category: draft.category || null,
      is_active: true
    });
    setItems([created, ...items]);
    setDraft({ question: "", answer: "", category: "" });
  }

  async function updateItem(id: string, payload: Partial<KnowledgeBaseItem>) {
    const updated = await api.updateKnowledgeBaseItem(id, payload);
    setItems(items.map((item) => (item.id === id ? updated : item)));
  }

  async function deleteItem(id: string) {
    await api.deleteKnowledgeBaseItem(id);
    setItems(items.filter((item) => item.id !== id));
  }

  return (
    <div className="space-y-6">
      <form onSubmit={addItem} className="rounded-md border border-slate-200 bg-white p-4">
        <div className="grid gap-3 md:grid-cols-[1fr_1fr_180px_auto]">
          <input
            className="rounded-md border border-slate-300 px-3 py-2 text-sm"
            placeholder="Question"
            value={draft.question}
            onChange={(event) => setDraft({ ...draft, question: event.target.value })}
            required
          />
          <input
            className="rounded-md border border-slate-300 px-3 py-2 text-sm"
            placeholder="Approved answer"
            value={draft.answer}
            onChange={(event) => setDraft({ ...draft, answer: event.target.value })}
            required
          />
          <input
            className="rounded-md border border-slate-300 px-3 py-2 text-sm"
            placeholder="Category"
            value={draft.category}
            onChange={(event) => setDraft({ ...draft, category: event.target.value })}
          />
          <button title="Add FAQ" className="inline-flex items-center justify-center gap-2 rounded-md bg-sea px-4 py-2 text-sm font-medium text-white">
            <Plus className="h-4 w-4" />
            Add
          </button>
        </div>
      </form>

      <div className="space-y-3">
        {items.map((item) => (
          <div key={item.id} className="rounded-md border border-slate-200 bg-white p-4">
            <div className="grid gap-3 md:grid-cols-[1fr_1fr_160px_auto_auto]">
              <input
                className="rounded-md border border-slate-300 px-3 py-2 text-sm"
                value={item.question}
                onChange={(event) => setItems(items.map((row) => (row.id === item.id ? { ...row, question: event.target.value } : row)))}
              />
              <input
                className="rounded-md border border-slate-300 px-3 py-2 text-sm"
                value={item.answer}
                onChange={(event) => setItems(items.map((row) => (row.id === item.id ? { ...row, answer: event.target.value } : row)))}
              />
              <input
                className="rounded-md border border-slate-300 px-3 py-2 text-sm"
                value={item.category || ""}
                onChange={(event) => setItems(items.map((row) => (row.id === item.id ? { ...row, category: event.target.value } : row)))}
              />
              <button
                title="Save FAQ"
                onClick={() => updateItem(item.id, item)}
                className="inline-flex items-center justify-center rounded-md border border-slate-300 px-3 py-2 text-slate-700 hover:bg-slate-50"
              >
                <Save className="h-4 w-4" />
              </button>
              <button
                title="Delete FAQ"
                onClick={() => deleteItem(item.id)}
                className="inline-flex items-center justify-center rounded-md border border-red-200 px-3 py-2 text-red-600 hover:bg-red-50"
              >
                <Trash2 className="h-4 w-4" />
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
