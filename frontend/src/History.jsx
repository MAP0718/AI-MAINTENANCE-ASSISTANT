import { useEffect, useState } from "react";
import api from "./api";

export default function History() {
  const [items, setItems] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    api.get("/complaints")
      .then((res) => setItems(res.data))
      .catch(() => setError("Could not load complaints"));
  }, []);                             

  return (
    <div className="mt-6 space-y-2">
      <h2 className="text-xl font-bold">Saved complaints</h2>
      {error && <p className="text-red-600">{error}</p>}
      {[...items].reverse().map((item) => (         
        <div key={item.id} className="border rounded p-3">
          <p>{item.complaint}</p>
          <p className="text-sm text-gray-600">{item.category} · {item.priority}</p>
        </div>
      ))}
    </div>
  );
}