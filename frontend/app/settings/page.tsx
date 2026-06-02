import { BusinessSettingsForm } from "@/components/BusinessSettingsForm";
import { api, DEFAULT_BUSINESS_ID, type Business } from "@/lib/api";

export default async function SettingsPage() {
  let business: Business | null = null;
  try {
    business = await api.business(DEFAULT_BUSINESS_ID);
  } catch {
    business = null;
  }

  return (
    <section className="p-6">
      <div className="mb-6">
        <h1 className="text-2xl font-semibold text-ink">Settings</h1>
        <p className="text-sm text-slate-500">Business profile and escalation routing</p>
      </div>
      <BusinessSettingsForm initialBusiness={business} />
    </section>
  );
}
