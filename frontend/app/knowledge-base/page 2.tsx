import { KnowledgeBaseEditor } from "@/components/KnowledgeBaseEditor";
import { api } from "@/lib/api";

export default async function KnowledgeBasePage() {
  const items = await api.knowledgeBase();

  return (
    <section className="p-6">
      <div className="mb-6">
        <h1 className="text-2xl font-semibold text-ink">Knowledge Base</h1>
        <p className="text-sm text-slate-500">Approved FAQ answers the receptionist can use</p>
      </div>
      <KnowledgeBaseEditor initialItems={items} />
    </section>
  );
}
