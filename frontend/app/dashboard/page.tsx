import { ConversationCard } from "@/components/ConversationCard";
import { api } from "@/lib/api";

export default async function DashboardPage() {
  const [stats, conversations] = await Promise.all([api.stats(), api.conversations()]);
  const recent = conversations.slice(0, 5);

  return (
    <section className="p-6">
      <div className="mb-6">
        <h1 className="text-2xl font-semibold text-ink">Dashboard</h1>
        <p className="text-sm text-slate-500">Live phone receptionist activity</p>
      </div>
      <div className="grid gap-4 md:grid-cols-4">
        {[
          ["Total calls", stats.total_calls],
          ["Completed calls", stats.completed_calls],
          ["Escalated calls", stats.escalated_calls],
          ["New leads", stats.new_leads]
        ].map(([label, value]) => (
          <div key={label} className="rounded-md border border-slate-200 bg-white p-4">
            <p className="text-sm text-slate-500">{label}</p>
            <p className="mt-2 text-3xl font-semibold text-ink">{value}</p>
          </div>
        ))}
      </div>
      <div className="mt-8">
        <h2 className="mb-3 text-lg font-semibold text-ink">Recent conversations</h2>
        <div className="grid gap-3 lg:grid-cols-2">
          {recent.map((conversation) => <ConversationCard key={conversation.id} conversation={conversation} />)}
        </div>
      </div>
    </section>
  );
}
