import { StatusBadge } from "@/components/StatusBadge";
import { api } from "@/lib/api";

export default async function ConversationDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const conversation = await api.conversation(id);

  return (
    <section className="p-6">
      <div className="mb-6 flex items-start justify-between gap-4">
        <div>
          <h1 className="text-2xl font-semibold text-ink">{conversation.caller_name || conversation.caller_phone || "Unknown caller"}</h1>
          <p className="text-sm text-slate-500">{conversation.twilio_call_sid || "No Twilio SID"}</p>
        </div>
        <StatusBadge status={conversation.status} />
      </div>
      <div className="grid gap-5 lg:grid-cols-[2fr_1fr]">
        <div className="rounded-md border border-slate-200 bg-white p-5">
          <h2 className="mb-3 text-lg font-semibold text-ink">Transcript</h2>
          <pre className="whitespace-pre-wrap text-sm leading-6 text-slate-700">{conversation.transcript_text || "No transcript captured."}</pre>
        </div>
        <div className="space-y-5">
          <div className="rounded-md border border-slate-200 bg-white p-5">
            <h2 className="mb-2 text-lg font-semibold text-ink">Summary</h2>
            <p className="text-sm text-slate-700">{conversation.summary || "No summary yet."}</p>
          </div>
          <div className="rounded-md border border-slate-200 bg-white p-5">
            <h2 className="mb-2 text-lg font-semibold text-ink">Next Action</h2>
            <p className="text-sm text-slate-700">{conversation.next_action || "Pending"}</p>
          </div>
          <div className="rounded-md border border-slate-200 bg-white p-5">
            <h2 className="mb-2 text-lg font-semibold text-ink">Intent</h2>
            <p className="text-sm text-slate-700">{conversation.detected_intent || "Pending"}</p>
          </div>
        </div>
      </div>
    </section>
  );
}
