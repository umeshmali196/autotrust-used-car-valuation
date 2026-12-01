import { useEffect, useMemo, useState } from "react";
import api from "./api";
import { useAuth } from "./auth";

const brands = ["Maruti", "Hyundai", "Honda", "Tata", "Mahindra", "Toyota", "Kia"];
const cities = ["Delhi", "Mumbai", "Bengaluru", "Chennai", "Hyderabad", "Pune", "Ahmedabad"];
const initialForm = {
  year: "", km: "", brand: "Maruti", model_name: "Swift", variant: "VXI", city: "Delhi", fuel: "Petrol",
  transmission: "Manual", owner_type: "First", ownership_count: 1, mileage: "18", engine: "1200", power: "85",
  asking_price: "", annual_km: "12000", ownership_years: "3", insurance_status: "Active", accident_history: "None",
  service_history: "Complete", engine_condition: "Good", tyre_condition: "Good", documents_verified: "Yes",
  accident_signs: "No", service_records: "Available", body_type: "Hatchback", color: "White", registration_state: "DL",
};
const ownerMap = { First: 1, Second: 2, Third: 3, "Fourth+": 4 };
const money = (value) => `Rs. ${Math.round(Number(value || 0)).toLocaleString("en-IN")}`;

export default function Dashboard() {
  const { logout, user } = useAuth();
  const [view, setView] = useState("valuation");
  const [form, setForm] = useState(initialForm);
  const [prediction, setPrediction] = useState(null);
  const [history, setHistory] = useState([]);
  const [listings, setListings] = useState([]);
  const [market, setMarket] = useState(null);
  const [compareIds, setCompareIds] = useState([]);
  const [comparison, setComparison] = useState(null);
  const [evidence, setEvidence] = useState([]);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");

  const loadData = async () => {
    const results = await Promise.allSettled([
      api.get("/history"),
      api.get("/listings"),
      api.get("/market-data", { params: { city: form.city } }),
    ]);
    const [historyRes, listingsRes, marketRes] = results;
    if (historyRes.status === "fulfilled") setHistory(historyRes.value.data);
    if (listingsRes.status === "fulfilled") setListings(listingsRes.value.data);
    if (marketRes.status === "fulfilled") setMarket(marketRes.value.data);
    const failed = results
      .map((result, index) => result.status === "rejected" ? ["valuation history", "marketplace", "market data"][index] : null)
      .filter(Boolean);
    if (failed.length) setMessage(`Could not load ${failed.join(" or ")}. Refresh after restarting the backend.`);
  };
  useEffect(() => { loadData().catch(() => setMessage("Could not connect to the AutoTrust backend. Start backend/app.py, then refresh.")); }, []);
  useEffect(() => { api.get("/market-data", { params: { city: form.city } }).then((r) => setMarket(r.data)).catch(() => {}); }, [form.city]);

  const change = (event) => {
    const { name, value } = event.target;
    setForm((old) => ({ ...old, [name]: value, ...(name === "owner_type" ? { ownership_count: ownerMap[value] } : {}) }));
  };
  const predict = async (event) => {
    event.preventDefault(); setLoading(true); setMessage("");
    try { const { data } = await api.post("/predict", form); setPrediction(data); setView("decision"); await loadData(); }
    catch (err) { setMessage(err.response?.data?.message || "Valuation failed."); }
    finally { setLoading(false); }
  };
  const upload = async (event, documentType) => {
    const files = Array.from(event.target.files || []); if (!files.length) return;
    const data = new FormData(); files.forEach((file) => data.append("files", file)); data.append("document_type", documentType);
    try { const response = await api.post("/evidence", data); setEvidence((old) => [...old, ...response.data.files]); setMessage("Evidence uploaded securely to this local AutoTrust instance."); }
    catch (err) { setMessage(err.response?.data?.message || "Upload failed."); }
  };
  const publish = async () => {
    if (!prediction) return setMessage("Run a valuation before publishing a listing.");
    try { await api.post("/listings", { ...prediction, ...form, title: `${form.year} ${form.brand} ${form.model_name}`, price: form.asking_price || prediction.negotiation.maximum_safe_price }); setMessage("Listing published."); await loadData(); setView("marketplace"); }
    catch { setMessage("Could not publish this listing."); }
  };
  const compare = async () => {
    const selected = allCars.filter((car) => compareIds.includes(car.key));
    try { const { data } = await api.post("/compare", { cars: selected }); setComparison(data); }
    catch (err) { setMessage(err.response?.data?.message || "Choose two to four vehicles."); }
  };
  const allCars = useMemo(() => [...listings.map((x) => ({ ...x, key: `l-${x.id}`, price: x.price })), ...history.map((x) => ({ ...x, key: `h-${x.id}`, title: `${x.year} ${x.brand || x.company} ${x.model_name || ""}`, price: x.predicted_price }))], [listings, history]);
  const toggleCompare = (key) => setCompareIds((old) => old.includes(key) ? old.filter((id) => id !== key) : old.length < 4 ? [...old, key] : old);

  return <main className="min-h-screen bg-slate-50 text-slate-900">
    <header className="no-print border-b border-slate-200 bg-slate-950 text-white"><div className="mx-auto flex max-w-7xl flex-col gap-4 px-5 py-5 lg:flex-row lg:items-center lg:justify-between">
      <div><p className="text-xs font-bold uppercase tracking-[.2em] text-cyan-300">Verified used-car buying platform</p><h1 className="text-2xl font-black">AutoTrust</h1><p className="text-sm text-slate-300">AI valuation, inspection, risk and purchase decisions · {user?.email}</p></div>
      <div className="flex flex-wrap gap-2">{["valuation", "decision", "compare", "marketplace", "inspection", "reports"].map((item) => <Nav key={item} label={item} active={view === item} onClick={() => setView(item)} />)}{user?.is_admin && <Nav label="admin" onClick={() => window.location.assign("/admin")} />}<button className="rounded-lg border border-slate-600 px-3 py-2 text-sm font-bold" onClick={logout}>Logout</button></div>
    </div></header>
    {message && <div className="no-print mx-auto max-w-7xl px-5 pt-4"><div className="rounded-lg border border-cyan-200 bg-cyan-50 p-3 text-sm font-semibold text-cyan-950">{message}</div></div>}
    <section className="no-print mx-auto grid max-w-7xl gap-4 px-5 py-5 md:grid-cols-4"><Stat label="Saved valuations" value={history.length} /><Stat label="Marketplace cars" value={listings.length} /><Stat label="Evidence files" value={evidence.length} /><Stat label="Market demand" value={market?.demand || "Loading"} /></section>
    {view === "valuation" && <section className="mx-auto grid max-w-7xl gap-5 px-5 pb-10 lg:grid-cols-[1fr_360px]"><ValuationForm form={form} change={change} predict={predict} loading={loading} /><aside className="space-y-4"><MarketCard market={market} /><Checklist form={form} change={change} compact /></aside></section>}
    {view === "decision" && <section className="mx-auto max-w-7xl px-5 pb-10"><Decision prediction={prediction} onPublish={publish} /><div className="mt-5 grid gap-5 lg:grid-cols-2"><MarketCard market={prediction?.market_snapshot || market} /><Evidence evidence={evidence} onUpload={upload} /></div></section>}
    {view === "inspection" && <section className="mx-auto grid max-w-7xl gap-5 px-5 pb-10 lg:grid-cols-2"><Checklist form={form} change={change} /><Evidence evidence={evidence} onUpload={upload} /></section>}
    {view === "compare" && <section className="mx-auto max-w-7xl px-5 pb-10"><Compare cars={allCars} ids={compareIds} toggle={toggleCompare} run={compare} result={comparison} /></section>}
    {view === "marketplace" && <section className="mx-auto max-w-7xl px-5 pb-10"><div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">{listings.map((car) => <CarCard key={car.id} car={car} />)}{!listings.length && <Blank text="No marketplace listings yet. Create one from your decision report." />}</div></section>}
    {view === "reports" && <section className="mx-auto max-w-7xl px-5 pb-10"><Decision prediction={prediction || history[0]} onPublish={publish} report /></section>}
  </main>;
}

function ValuationForm({ form, change, predict, loading }) { return <form onSubmit={predict} className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"><p className="text-xs font-bold uppercase tracking-wider text-cyan-700">Step 1 · Verified intake</p><h2 className="text-2xl font-black">Build an AutoTrust decision report</h2><p className="mt-1 text-sm text-slate-500">Add the seller’s asking price to activate low-price fraud screening.</p><div className="mt-5 grid gap-4 md:grid-cols-3"><Field label="Year" name="year" type="number" value={form.year} onChange={change} required /><Field label="KM driven" name="km" type="number" value={form.km} onChange={change} required /><Field label="Seller asking price" name="asking_price" type="number" value={form.asking_price} onChange={change} /><Field label="Brand" name="brand" value={form.brand} onChange={change} options={brands} /><Field label="Model" name="model_name" value={form.model_name} onChange={change} /><Field label="City" name="city" value={form.city} onChange={change} options={cities} /><Field label="Fuel" name="fuel" value={form.fuel} onChange={change} options={["Petrol", "Diesel", "CNG", "Electric"]} /><Field label="Mileage (km/l)" name="mileage" type="number" value={form.mileage} onChange={change} /><Field label="Ownership period" name="ownership_years" value={form.ownership_years} onChange={change} options={["1", "2", "3"]} /></div><button disabled={loading} className="mt-6 rounded-lg bg-cyan-700 px-5 py-3 font-bold text-white disabled:bg-cyan-300">{loading ? "Analysing vehicle…" : "Generate decision report"}</button></form>; }
function Decision({ prediction, onPublish, report }) { if (!prediction) return <Blank text="Run a valuation first to generate a complete AutoTrust decision report." />; const r = prediction.risk_assessment; const n = prediction.negotiation; const o = prediction.ownership_cost; return <div className="report-document space-y-5">{report && <div className="no-print flex justify-end"><button onClick={() => window.print()} className="rounded-lg bg-cyan-700 px-5 py-3 font-bold text-white">Download professional PDF report</button></div>}<div className="rounded-xl bg-slate-950 p-6 text-white"><p className="text-xs font-bold uppercase tracking-widest text-cyan-300">{report ? "AutoTrust professional decision report" : "Step 2 · Buy with confidence"}</p><h2 className="mt-1 text-3xl font-black">{prediction.year} {prediction.brand || prediction.company} {prediction.model_name || ""}</h2><div className="mt-5 grid gap-3 md:grid-cols-4"><DarkStat label="AI fair value" value={money(prediction.predicted_price)} /><DarkStat label="Inspection health" value={`${prediction.inspection_score || "-"}/100`} /><DarkStat label="Risk level" value={r?.level || "Pending"} /><DarkStat label="Safe maximum" value={money(n?.maximum_safe_price)} /></div></div><div className="grid gap-5 lg:grid-cols-3"><Panel title="Fraud & trust signals"><Badge label={`${r?.level || "Unknown"} risk · ${r?.score || 0}/100`} tone={r?.level} />{(r?.flags || []).map((x) => <p key={x} className="mt-3 rounded-lg bg-slate-50 p-3 text-sm">{x}</p>)}</Panel><Panel title="Negotiation assistant"><Line label="Recommended offer" value={money(n?.recommended_offer)} /><Line label="Maximum safe price" value={money(n?.maximum_safe_price)} /><Line label="Fair market range" value={`${money(n?.fair_range?.low)} – ${money(n?.fair_range?.high)}`} />{(n?.reasons || []).slice(0, 2).map((x) => <p className="mt-3 text-sm text-slate-600" key={x}>• {x}</p>)}</Panel><Panel title="3-year ownership cost"><Line label="Fuel / charging" value={money(o?.fuel)} /><Line label="Insurance" value={money(o?.insurance)} /><Line label="Maintenance + repair reserve" value={money((o?.maintenance || 0) + (o?.repair_reserve || 0))} /><Line label="Estimated monthly EMI" value={money(o?.monthly_emi)} /><p className="mt-3 border-t pt-3 font-black">Total commitment: {money(o?.total_commitment)}</p></Panel></div>{!report && <button onClick={onPublish} className="rounded-lg bg-emerald-600 px-5 py-3 font-bold text-white">Publish verified marketplace listing</button>}</div>; }
function Checklist({ form, change, compact }) { const fields = [["Engine condition", "engine_condition", ["Good", "Average", "Poor"]], ["Tyre condition", "tyre_condition", ["Good", "Average", "Poor"]], ["RC/documents verified", "documents_verified", ["Yes", "No"]], ["Accident signs", "accident_signs", ["No", "Minor", "Major"]], ["Service records", "service_records", ["Available", "Unavailable"]]]; return <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"><p className="text-xs font-bold uppercase tracking-wider text-cyan-700">Inspection checklist</p><h2 className="text-xl font-black">Evidence-based vehicle health</h2><div className={`mt-4 grid gap-3 ${compact ? "" : "md:grid-cols-2"}`}>{fields.map(([label, name, options]) => <Field key={name} label={label} name={name} value={form[name]} onChange={change} options={options} />)}</div></div>; }
function Evidence({ evidence, onUpload }) { return <div className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"><p className="text-xs font-bold uppercase tracking-wider text-cyan-700">Local evidence vault</p><h2 className="text-xl font-black">Photos and document verification</h2><p className="mt-1 text-sm text-slate-500">Files are stored locally for this development project. Do not upload sensitive originals in a public deployment.</p>{onUpload && <div className="mt-4 grid gap-3 sm:grid-cols-2">{[["Vehicle photos", "photo"], ["RC / insurance / service proof", "document"]].map(([label, type]) => <label className="cursor-pointer rounded-lg border border-dashed border-cyan-300 bg-cyan-50 p-4 text-sm font-bold text-cyan-900" key={type}>{label}<input className="mt-2 block w-full text-xs" multiple accept="image/*,.pdf" type="file" onChange={(e) => onUpload(e, type)} /></label>)}</div>}<div className="mt-4 grid grid-cols-2 gap-2">{evidence.map((file) => <a className="truncate rounded bg-slate-100 p-2 text-xs font-semibold text-cyan-800" href={`http://127.0.0.1:5000${file.url}`} key={`${file.url}-${file.name}`} target="_blank">{file.name}</a>)}</div></div>; }
function Compare({ cars, ids, toggle, run, result }) { return <div><div className="flex flex-wrap items-end justify-between gap-3"><div><p className="text-xs font-bold uppercase tracking-wider text-cyan-700">Step 3 · Compare before buying</p><h2 className="text-2xl font-black">Choose up to four cars</h2></div><button onClick={run} className="rounded-lg bg-cyan-700 px-5 py-3 font-bold text-white">Compare selected ({ids.length})</button></div><div className="mt-5 grid gap-3 md:grid-cols-2">{cars.map((car) => <label className={`cursor-pointer rounded-xl border p-4 ${ids.includes(car.key) ? "border-cyan-600 bg-cyan-50" : "border-slate-200 bg-white"}`} key={car.key}><input checked={ids.includes(car.key)} onChange={() => toggle(car.key)} type="checkbox" /> <span className="ml-2 font-bold">{car.title}</span><p className="mt-2 text-sm text-slate-500">{money(car.price)} · {car.city || "City unavailable"} · score {car.inspection_score || "—"}</p></label>)}{!cars.length && <Blank text="Save valuations or publish listings to compare them." />}</div>{result && <div className="mt-6"><div className="rounded-xl bg-emerald-50 p-4 font-bold text-emerald-950">Recommended: {result.recommendation.selected.title || `${result.recommendation.selected.year} ${result.recommendation.selected.brand}`} — {result.recommendation.reason}</div><div className="mt-4 grid gap-4 lg:grid-cols-2">{result.cars.map((car) => <Panel key={car.key} title={car.title || `${car.year} ${car.brand}`}><Line label="AutoTrust value score" value={`${car.value_score}/100`} /><Line label="Risk" value={`${car.risk_assessment.level} (${car.risk_assessment.score}/100)`} /><Line label="3-year commitment" value={money(car.ownership_cost.total_commitment)} /><Line label="Estimated resale" value={money(car.estimated_resale_value)} /></Panel>)}</div></div>}</div>; }
function MarketCard({ market }) { return <Panel title="Market intelligence"><p className="text-sm text-slate-500">{market?.source || "Loading market signal…"}</p><div className="mt-4 grid grid-cols-3 gap-2"><Line label="Petrol" value={market ? `${money(market.petrol_per_litre)}/L` : "—"} /><Line label="Diesel" value={market ? `${money(market.diesel_per_litre)}/L` : "—"} /><Line label="City demand" value={market?.demand || "—"} /></div><p className="mt-4 text-xs text-amber-700">Demo feed for college use — replace with a licensed provider for production.</p></Panel>; }
function CarCard({ car }) { return <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"><p className="text-xs font-bold uppercase text-cyan-700">{car.city} · {car.fuel}</p><h3 className="mt-1 text-lg font-black">{car.title}</h3><p className="mt-3 text-2xl font-black">{money(car.price)}</p><p className="mt-3 text-sm text-slate-500">{car.year} · {Number(car.km).toLocaleString("en-IN")} km · Inspection {car.inspection_score}/100</p><p className="mt-3 text-sm">{car.description}</p></div>; }
function Field({ label, name, value, onChange, options, type = "text", required }) { return <label className="block text-sm font-bold text-slate-700">{label}{options ? <select className="mt-1 w-full rounded-lg border border-slate-300 bg-white p-2.5 font-normal" name={name} value={value} onChange={onChange}>{options.map((x) => <option key={x}>{x}</option>)}</select> : <input required={required} className="mt-1 w-full rounded-lg border border-slate-300 p-2.5 font-normal" name={name} type={type} value={value} onChange={onChange} />}</label>; }
function Nav({ label, active, onClick }) { return <button onClick={onClick} className={`rounded-lg px-3 py-2 text-sm font-bold capitalize ${active ? "bg-cyan-500 text-slate-950" : "bg-slate-800 text-slate-100 hover:bg-slate-700"}`}>{label}</button>; }
function Stat({ label, value }) { return <div className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm"><p className="text-sm font-bold text-slate-500">{label}</p><p className="mt-1 text-2xl font-black">{value}</p></div>; }
function DarkStat({ label, value }) { return <div className="rounded-lg bg-slate-800 p-3"><p className="text-xs font-bold text-slate-400">{label}</p><p className="mt-1 text-lg font-black">{value}</p></div>; }
function Panel({ title, children }) { return <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"><h3 className="font-black">{title}</h3>{children}</div>; }
function Line({ label, value }) { return <div className="mt-3"><p className="text-xs font-bold uppercase tracking-wide text-slate-500">{label}</p><p className="font-bold">{value}</p></div>; }
function Badge({ label, tone }) { return <span className={`mt-3 inline-block rounded-full px-3 py-1 text-sm font-black ${tone === "High" ? "bg-red-100 text-red-800" : tone === "Medium" ? "bg-amber-100 text-amber-800" : "bg-emerald-100 text-emerald-800"}`}>{label}</span>; }
function Blank({ text }) { return <div className="rounded-xl border border-dashed border-slate-300 bg-white p-8 text-center text-slate-500">{text}</div>; }
