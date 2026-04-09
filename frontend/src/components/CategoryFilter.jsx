const CATEGORIES = [
  { key: null, label: "Today's Word" },
  { key: "office", label: "Office" },
  { key: "home", label: "Home" },
  { key: "social", label: "Social" },
  { key: "automotive", label: "Automotive / AI" },
];

export default function CategoryFilter({ selected, onSelect }) {
  return (
    <div className="flex flex-wrap gap-2 mb-8 justify-center">
      {CATEGORIES.map((cat) => (
        <button
          key={cat.key ?? "today"}
          onClick={() => onSelect(cat.key)}
          className={`px-4 py-1.5 rounded-full text-sm border transition ${
            selected === cat.key
              ? "bg-gray-800 text-white border-gray-800"
              : "bg-white text-gray-600 border-gray-200 hover:border-gray-400"
          }`}
        >
          {cat.label}
        </button>
      ))}
    </div>
  );
}
