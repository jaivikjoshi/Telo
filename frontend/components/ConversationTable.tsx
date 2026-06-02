import Link from "next/link";
import type { ConversationListItem } from "@/lib/api";
import { StatusBadge } from "@/components/StatusBadge";

export function ConversationTable({ conversations }: { conversations: ConversationListItem[] }) {
  return (
    <div className="overflow-hidden rounded-md border border-slate-200 bg-white">
      <table className="min-w-full divide-y divide-slate-200 text-sm">
        <thead className="bg-slate-50 text-left text-xs font-semibold uppercase tracking-wide text-slate-500">
          <tr>
            <th className="px-4 py-3">Caller</th>
            <th className="px-4 py-3">Status</th>
            <th className="px-4 py-3">Intent</th>
            <th className="px-4 py-3">Summary</th>
            <th className="px-4 py-3">Started</th>
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {conversations.map((conversation) => (
            <tr key={conversation.id} className="hover:bg-slate-50">
              <td className="px-4 py-3">
                <Link className="font-medium text-sea hover:underline" href={`/conversations/${conversation.id}`}>
                  {conversation.caller_name || conversation.caller_phone || "Unknown caller"}
                </Link>
              </td>
              <td className="px-4 py-3"><StatusBadge status={conversation.status} /></td>
              <td className="px-4 py-3 text-slate-700">{conversation.detected_intent || "Pending"}</td>
              <td className="max-w-md px-4 py-3 text-slate-600">{conversation.summary || "No summary yet."}</td>
              <td className="px-4 py-3 text-slate-500">{new Date(conversation.started_at).toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
