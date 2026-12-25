import { useState } from "react";
import Triage from "./Triage";
import History from "./History";
import Ask from "./Ask";

export default function App() {
  const [tab, setTab] = useState("complaint");
  const [count, setCount] = useState(0);
  const [show, setShow] = useState(false);

  const style = (name) =>
    `px-4 py-2 rounded border ${tab === name ? "bg-blue-600 text-white" : ""}`;

  return (
    <div className="max-w-2xl mx-auto p-6">
      <h1 className="text-3xl font-bold text-blue-600 mb-4">Maintenance Assistant</h1>

      <div className="flex gap-2 mb-6">
        <button className={style("complaint")} onClick={() => setTab("complaint")}>
          Report a Problem
        </button>
        <button className={style("ask")} onClick={() => setTab("ask")}>
          Ask the Manuals
        </button>
      </div>

      {tab === "complaint" && (
        <>
          <Triage onSaved={() => setCount(count + 1)} />
          <button className="mt-6 border rounded px-4 py-2" onClick={() => setShow(!show)}>
            {show ? "Hide saved complaints" : "Show saved complaints"}
          </button>
          {show && <History key={count} />}
        </>
      )}

      {tab === "ask" && <Ask />}
    </div>
  );
}