import { ConversationTable } from "@/components/ConversationTable";
import { api } from "@/lib/api";

export default async function ConversationsPage() {
  const conversations = await api.conversations();

  return (
    <section className="p-6">
      <div className="mb-6">
        <h1 className="text-2xl font-semibold text-ink">Conversations</h1>
        <p className="text-sm text-slate-500">Call records, summaries, and follow-up status</p>
      </div>
      <ConversationTable conversations={conversations} />
    </section>
  );
}
