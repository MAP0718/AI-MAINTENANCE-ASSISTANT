import { useState } from "react";
import api from "./api";

export default function Triage({ onSaved }) {
    const [text, setText] = useState("");
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");
    async function submit() {
        setLoading(true);
        setError("");
        setResult(null);
        try {
            const res = await api.post("/triage", { complaint: text });
            setResult(res.data);
            setText("")
            onSaved();
        } catch {
            setError("Something went wrong. Is the backend running?");
        }
        setLoading(false);
    }

    return (
        <div className="space-y-3">
            <textarea className="w-full border rounded p-2" rows="3" value={text}
                placeholder="Describe the problem" onChange={(e) => setText(e.target.value)} />
            <button className="bg-blue-600 text-white px-4 py-2 rounded disabled:opacity-50"
                disabled={loading || text.length < 5} onClick={submit}>
                {loading ? "Checking..." : "Submit"}
            </button>
            {error && <p className="text-red-600">{error}</p>}
            {result && (
                <div className="border rounded p-3">
                    <p><b>Category:</b> {result.category}</p>
                    <p><b>Priority:</b> {result.priority}</p>
                    <p><b>Reason: </b>{result.reason}</p>
                </div>
            )}
        </div>
    );
}