import Link from "next/link";
import type { ConversationListItem } from "@/lib/api";
import { StatusBadge } from "@/components/StatusBadge";

export function ConversationCard({ conversation }: { conversation: ConversationListItem }) {
  return (
    <Link href={`/conversations/${conversation.id}`} className="block rounded-md border border-slate-200 bg-white p-4 hover:border-sea">
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="font-medium text-ink">{conversation.caller_name || conversation.caller_phone || "Unknown caller"}</p>
          <p className="mt-1 text-sm text-slate-500">{conversation.detected_intent || "Intent pending"}</p>
        </div>
        <StatusBadge status={conversation.status} />
      </div>
      <p className="mt-3 line-clamp-2 text-sm text-slate-600">{conversation.summary || "No summary captured yet."}</p>
    </Link>
  );
}
