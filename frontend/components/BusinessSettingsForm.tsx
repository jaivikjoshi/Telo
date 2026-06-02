"use client";

import { FormEvent, useState } from "react";
import { Save } from "lucide-react";
import { api, DEFAULT_BUSINESS_ID, type Business } from "@/lib/api";

const emptyBusiness: Business = {
  id: DEFAULT_BUSINESS_ID,
  name: "",
  phone_number: "",
  address: "",
  timezone: "America/Toronto",
  escalation_phone: ""
};

export function BusinessSettingsForm({ initialBusiness }: { initialBusiness: Business | null }) {
  const [business, setBusiness] = useState<Business>(initialBusiness || emptyBusiness);
  const [saved, setSaved] = useState(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const savedBusiness = await api.saveBusiness(business);
    setBusiness(savedBusiness);
    setSaved(true);
  }

  return (
    <form onSubmit={submit} className="max-w-3xl rounded-md border border-slate-200 bg-white p-5">
      <div className="grid gap-4 md:grid-cols-2">
        <label className="space-y-1 text-sm font-medium text-slate-700">
          Business name
          <input className="w-full rounded-md border border-slate-300 px-3 py-2" value={business.name} onChange={(event) => setBusiness({ ...business, name: event.target.value })} required />
        </label>
        <label className="space-y-1 text-sm font-medium text-slate-700">
          Phone number
          <input className="w-full rounded-md border border-slate-300 px-3 py-2" value={business.phone_number || ""} onChange={(event) => setBusiness({ ...business, phone_number: event.target.value })} />
        </label>
        <label className="space-y-1 text-sm font-medium text-slate-700 md:col-span-2">
          Address
          <input className="w-full rounded-md border border-slate-300 px-3 py-2" value={business.address || ""} onChange={(event) => setBusiness({ ...business, address: event.target.value })} />
        </label>
        <label className="space-y-1 text-sm font-medium text-slate-700">
          Timezone
          <input className="w-full rounded-md border border-slate-300 px-3 py-2" value={business.timezone} onChange={(event) => setBusiness({ ...business, timezone: event.target.value })} />
        </label>
        <label className="space-y-1 text-sm font-medium text-slate-700">
          Escalation phone
          <input className="w-full rounded-md border border-slate-300 px-3 py-2" value={business.escalation_phone || ""} onChange={(event) => setBusiness({ ...business, escalation_phone: event.target.value })} />
        </label>
      </div>
      <div className="mt-5 flex items-center gap-3">
        <button className="inline-flex items-center gap-2 rounded-md bg-sea px-4 py-2 text-sm font-medium text-white">
          <Save className="h-4 w-4" />
          Save
        </button>
        {saved && <span className="text-sm text-emerald-700">Saved</span>}
      </div>
    </form>
  );
}
