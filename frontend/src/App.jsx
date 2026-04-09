import { useState, useEffect } from "react";
import WordCard from "./components/WordCard";
import CategoryFilter from "./components/CategoryFilter";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export default function App() {
  const [word, setWord] = useState(null);
  const [category, setCategory] = useState(null);
  const [loading, setLoading] = useState(true);

  const fetchWord = async (cat = null) => {
    setLoading(true);
    try {
      const url = cat
        ? `${API_BASE}/word/random?category=${cat}`
        : `${API_BASE}/word/today`;
      const res = await fetch(url);
      const data = await res.json();
      setWord(data);
    } catch (e) {
      console.error("Failed to fetch word", e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchWord(category);
  }, [category]);

  return (
    <div className="min-h-screen bg-gray-50 flex flex-col items-center px-4 py-10">
      <h1 className="text-3xl font-bold text-gray-800 mb-1">DeutschDaily</h1>
      <p className="text-gray-400 text-sm mb-8">A new German word, every day.</p>

      <CategoryFilter selected={category} onSelect={setCategory} />

      {loading ? (
        <p className="text-gray-400 mt-10">Loading...</p>
      ) : word ? (
        <WordCard word={word} onNext={() => fetchWord(category)} />
      ) : (
        <p className="text-red-400 mt-10">Could not load word.</p>
      )}
    </div>
  );
}
