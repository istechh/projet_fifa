import { useState } from "react";
import { Hotel, Users, Car, DollarSign, MessageSquare, ArrowRight, CheckCircle2, XCircle, Loader2, Timer, Sparkles, BarChart3, Building2, Moon, Sun } from "lucide-react";

const API_URL = "http://localhost:8000/prediction";

type FormData = {
  number_of_adults: number;
  number_of_children: number;
  number_of_weekend_nights: number;
  number_of_week_nights: number;
  car_parking_space: number;
  lead_time: number;
  market_segment_type: string;
  average_price: number;
  special_requests: number;
};

const initialForm: FormData = {
  number_of_adults: 2,
  number_of_children: 0,
  number_of_weekend_nights: 1,
  number_of_week_nights: 2,
  car_parking_space: 0,
  lead_time: 30,
  market_segment_type: "Online",
  average_price: 100,
  special_requests: 0,
};

type Result = {
  prediction_statut: string;
  statut_enregistrement: string;
} | null;

const segmentOptions = ["Online", "Offline", "Corporate", "Complementary", "Aviation"];

const inputBase = "block w-full rounded-xl border border-gray-200 bg-white/80 px-4 py-3 text-sm text-gray-900 outline-none transition-all placeholder:text-gray-400 focus:border-amber-400 focus:ring-2 focus:ring-amber-400/20";
const selectBase = "block w-full rounded-xl border border-gray-200 bg-white/80 px-4 py-3 text-sm text-gray-900 outline-none transition-all focus:border-amber-400 focus:ring-2 focus:ring-amber-400/20 appearance-none bg-[url('data:image/svg+xml;charset=utf-8,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2020%2020%22%20fill%3D%22%236b7280%22%3E%3Cpath%20fill-rule%3D%22evenodd%22%20d%3D%22M5.23%207.21a.75.75%200%20011.06.02L10%2011.168l3.71-3.938a.75.75%200%20111.08%201.04l-4.25%204.5a.75.75%200%2001-1.08%200l-4.25-4.5a.75.75%200%2001.02-1.06z%22%20clip-rule%3D%22evenodd%22%2F%3E%3C%2Fsvg%3E')] bg-[length:1.25rem] bg-[right_0.75rem_center] bg-no-repeat pr-10";

function App() {
  const [form, setForm] = useState<FormData>(initialForm);
  const [result, setResult] = useState<Result>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const update = (key: keyof FormData, value: string | number) =>
    setForm((prev) => ({ ...prev, [key]: value }));

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError("");
    setResult(null);

    try {
      const res = await fetch(API_URL, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(form),
      });

      if (!res.ok) {
        const errData = await res.json();
        throw new Error(errData.detail || `Erreur ${res.status}`);
      }

      const data = await res.json();
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Erreur de connexion");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-dvh bg-gradient-to-br from-amber-50 via-white to-orange-50">
      {/* Header */}
      <header className="border-b border-amber-100 bg-white/70 backdrop-blur-xl sticky top-0 z-20">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
          <div className="flex h-16 items-center gap-3">
            <div className="flex items-center justify-center rounded-xl bg-gradient-to-br from-amber-400 to-orange-500 p-2.5 shadow-lg shadow-amber-200">
              <Hotel size={20} className="text-white" />
            </div>
            <div className="flex-1">
              <h1 className="text-base font-bold tracking-tight text-gray-900">Hotel Booking</h1>
              <p className="text-[11px] text-gray-500">Prédiction d'annulation</p>
            </div>
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8 py-10">
        {/* Hero */}
        <div className="mb-12 text-center">
          <div className="mb-4 inline-flex items-center gap-2 rounded-full border border-amber-200 bg-amber-50 px-4 py-1.5 text-xs font-medium text-amber-700">
            <Sparkles size={14} />
            Analyse intelligente
          </div>
          <h2 className="text-3xl font-bold tracking-tight text-gray-900 sm:text-4xl">
            Vérifier une réservation
          </h2>
          <p className="mt-3 text-sm text-gray-500 max-w-lg mx-auto">
            Renseignez les informations de la réservation pour connaître le risque d'annulation estimé.
          </p>
        </div>

        {/* Main card */}
        <div className="rounded-2xl border border-amber-100 bg-white shadow-xl shadow-amber-100/50">
          <div className="border-b border-amber-50 px-6 py-4">
            <div className="flex items-center gap-2">
              <div className="rounded-lg bg-amber-100 p-1.5">
                <BarChart3 size={14} className="text-amber-600" />
              </div>
              <span className="text-sm font-semibold text-gray-800">Informations de la réservation</span>
            </div>
          </div>

          <form onSubmit={handleSubmit} className="p-6 sm:p-8">
            {/* Section: Impact majeur */}
            <div className="mb-10">
              <div className="mb-5 flex items-center gap-2">
                <div className="h-px flex-1 bg-gradient-to-r from-amber-200 to-transparent" />
                <span className="text-xs font-semibold uppercase tracking-widest text-amber-600">Impact majeur</span>
                <div className="h-px flex-1 bg-gradient-to-l from-amber-200 to-transparent" />
              </div>
              <div className="grid gap-5 sm:grid-cols-3">
                <FactorCard
                  icon={<Timer size={18} />}
                  label="Délai avant arrivée"
                  value={form.lead_time}
                  onChange={(v) => update("lead_time", v)}
                  unit="jours"
                />
                <FactorCard
                  icon={<DollarSign size={18} />}
                  label="Prix moyen par nuit"
                  value={form.average_price}
                  onChange={(v) => update("average_price", v)}
                  unit="devise"
                  step={0.01}
                />
                <FactorCard
                  icon={<MessageSquare size={18} />}
                  label="Demandes spéciales"
                  value={form.special_requests}
                  onChange={(v) => update("special_requests", v)}
                  unit="nombre"
                />
              </div>
            </div>

            {/* Section: Détails */}
            <div className="mb-10">
              <div className="mb-5 flex items-center gap-2">
                <div className="h-px flex-1 bg-gradient-to-r from-gray-200 to-transparent" />
                <span className="text-xs font-semibold uppercase tracking-widest text-gray-400">Détails du séjour</span>
                <div className="h-px flex-1 bg-gradient-to-l from-gray-200 to-transparent" />
              </div>
              <div className="grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
                <Field icon={<Users size={16} />} label="Adultes">
                  <input type="number" min={1} max={10} value={form.number_of_adults}
                    onChange={(e) => update("number_of_adults", +e.target.value)}
                    className={inputBase} />
                </Field>

                <Field icon={<Users size={16} />} label="Enfants">
                  <input type="number" min={0} max={10} value={form.number_of_children}
                    onChange={(e) => update("number_of_children", +e.target.value)}
                    className={inputBase} />
                </Field>

                <Field icon={<Sun size={16} />} label="Nuits week-end">
                  <input type="number" min={0} max={10} value={form.number_of_weekend_nights}
                    onChange={(e) => update("number_of_weekend_nights", +e.target.value)}
                    className={inputBase} />
                </Field>

                <Field icon={<Moon size={16} />} label="Nuits semaine">
                  <input type="number" min={0} max={20} value={form.number_of_week_nights}
                    onChange={(e) => update("number_of_week_nights", +e.target.value)}
                    className={inputBase} />
                </Field>

                <Field icon={<Car size={16} />} label="Parking">
                  <select value={form.car_parking_space}
                    onChange={(e) => update("car_parking_space", +e.target.value)}
                    className={selectBase}>
                    <option value={0}>Non</option>
                    <option value={1}>Oui</option>
                  </select>
                </Field>

                <Field icon={<Building2 size={16} />} label="Segment marché">
                  <select value={form.market_segment_type}
                    onChange={(e) => update("market_segment_type", e.target.value)}
                    className={selectBase}>
                    {segmentOptions.map((o) => <option key={o}>{o}</option>)}
                  </select>
                </Field>
              </div>
            </div>

            {/* Submit */}
            <div className="flex flex-col items-center">
              <button type="submit" disabled={loading}
                className="group inline-flex items-center gap-2.5 rounded-xl bg-gradient-to-r from-amber-500 to-orange-500 px-10 py-3.5 text-sm font-semibold text-white shadow-lg shadow-amber-200 transition-all hover:from-amber-400 hover:to-orange-400 hover:shadow-xl hover:shadow-amber-200 active:scale-[0.97] disabled:opacity-60">
                {loading ? <Loader2 size={18} className="animate-spin" /> : <ArrowRight size={18} />}
                {loading ? "Analyse en cours..." : "Prédire le statut"}
              </button>
            </div>
          </form>
        </div>

        {/* Error */}
        {error && (
          <div className="mx-auto mt-8 max-w-md rounded-xl border border-red-200 bg-red-50 p-4 text-center text-sm text-red-700 shadow-lg shadow-red-100">
            <p className="font-medium">{error}</p>
          </div>
        )}

        {/* Result */}
        {result && (
          <div className="mx-auto mt-10 max-w-lg">
            <div className={`relative overflow-hidden rounded-2xl border-2 p-8 text-center shadow-xl ${
              result.prediction_statut === "Canceled"
                ? "border-red-200 bg-gradient-to-br from-red-50 to-white"
                : "border-emerald-200 bg-gradient-to-br from-emerald-50 to-white"
            }`}>
              <div className={`absolute -top-20 -right-20 h-40 w-40 rounded-full blur-3xl ${
                result.prediction_statut === "Canceled" ? "bg-red-100" : "bg-emerald-100"
              }`} />
              <div className="relative">
                <div className="mb-4 flex justify-center">
                  {result.prediction_statut === "Canceled"
                    ? <XCircle size={56} className="text-red-500" />
                    : <CheckCircle2 size={56} className="text-emerald-500" />}
                </div>
                <p className="text-lg font-bold text-gray-900">
                  {result.prediction_statut === "Canceled" ? "Réservation annulée" : "Réservation confirmée"}
                </p>
                <p className={`mt-2 text-sm font-medium ${
                  result.prediction_statut === "Canceled" ? "text-red-600" : "text-emerald-600"
                }`}>
                  Risque d'annulation {result.prediction_statut === "Canceled" ? "élevé" : "faible"}
                </p>
                <p className="mt-4 text-xs text-gray-400">{result.statut_enregistrement}</p>
              </div>
            </div>
          </div>
        )}

      </main>
    </div>
  );
}

function FactorCard({
  icon,
  label,
  value,
  onChange,
  unit,
  step,
}: {
  icon: React.ReactNode;
  label: string;
  value: number;
  onChange: (v: number) => void;
  unit: string;
  step?: number;
}) {
  return (
    <div className="group rounded-xl border-2 border-amber-100 bg-amber-50/50 p-5 transition-all hover:border-amber-300 hover:bg-amber-50 hover:shadow-md">
      <div className="flex items-center justify-between mb-3">
        <div className="flex items-center gap-2">
          <span className="text-amber-500">{icon}</span>
          <span className="text-sm font-semibold text-gray-800">{label}</span>
        </div>
        <span className="text-[10px] uppercase tracking-wider text-amber-500 font-medium">{unit}</span>
      </div>
      <input type="number" min={0} value={value} step={step}
        onChange={(e) => onChange(+e.target.value)}
        className="w-full rounded-lg border border-amber-200 bg-white px-3 py-2.5 text-center text-lg font-bold text-gray-900 outline-none transition-all focus:border-amber-400 focus:ring-2 focus:ring-amber-400/30" />
    </div>
  );
}

function Field({
  icon,
  label,
  children,
}: {
  icon: React.ReactNode;
  label: string;
  children: React.ReactNode;
}) {
  return (
    <label className="group block">
      <span className="mb-1.5 flex items-center gap-1.5 text-sm font-medium text-gray-600">
        <span className="text-gray-400 transition-colors group-hover:text-amber-500">{icon}</span>
        {label}
      </span>
      {children}
    </label>
  );
}

export default App;
