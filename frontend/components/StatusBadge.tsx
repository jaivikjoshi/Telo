const styles: Record<string, string> = {
  active: "bg-blue-50 text-blue-700 ring-blue-200",
  completed: "bg-emerald-50 text-emerald-700 ring-emerald-200",
  escalated: "bg-coral/10 text-coral ring-coral/30",
  failed: "bg-slate-100 text-slate-700 ring-slate-200"
};

export function StatusBadge({ status }: { status: string }) {
  return (
    <span className={`inline-flex rounded px-2 py-1 text-xs font-medium ring-1 ${styles[status] || styles.failed}`}>
      {status}
    </span>
  );
}
