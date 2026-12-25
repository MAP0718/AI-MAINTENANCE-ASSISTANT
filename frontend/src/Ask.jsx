import { useState } from "react";
import api from "./api";

export default function Ask() {
    const [question, setQuestion] = useState("");
    const [result, setResult] = useState(null);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState("");

    async function submit() {
        setLoading(true);
        setError("");
        setResult(null);
        try {
            const res = await api.post("/question", { question });
            setResult(res.data);
        } catch {
            setError("Something went wrong. Is the backend running?");
        }
        setLoading(false);
    }

    return (
        <div className="space-y-3">
            <input className="w-full border rounded p-2" value={question}
                placeholder="Why is my motor hot?" onChange={(e) => setQuestion(e.target.value)} />

            <button className="bg-blue-600 text-white px-4 py-2 rounded disabled:opacity-50"
                disabled={loading || question.length < 5} onClick={submit}>
                {loading ? "Searching..." : "Ask"}
            </button>

            {error && <p className="text-red-600">{error}</p>}

            {result && (
                <div className="border rounded p-3 space-y-2">
                    <p className="whitespace-pre-wrap">{result.answer}</p>

                    {!result.answer.startsWith("Not found") && (
                        <p className="text-sm text-gray-600">
                            <b>Sources:</b> {[...new Set(result.chunks.map((c) => c.source))].join(", ")}
                        </p>
                    )}
                </div>
            )}
        </div>
    );
}