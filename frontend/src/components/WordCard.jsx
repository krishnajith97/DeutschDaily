export default function WordCard({ word, onNext }) {
  return (
    <div className="bg-white rounded-2xl shadow-sm border border-gray-100 w-full max-w-md p-6">
      <div className="flex justify-between items-center mb-4">
        <span className="text-xs font-medium uppercase tracking-wide text-blue-500 bg-blue-50 px-3 py-1 rounded-full">
          {word.category}
        </span>
        <span className="text-xs text-gray-400">{word.grammar}</span>
      </div>

      <h2 className="text-2xl font-bold text-gray-800 mb-1">{word.word}</h2>
      <p className="text-gray-400 text-base mb-6">{word.translation}</p>

      <div className="bg-gray-50 rounded-xl p-4 mb-6">
        <p className="text-gray-700 text-sm mb-1">{word.example_de}</p>
        <p className="text-gray-400 text-sm italic">{word.example_en}</p>
      </div>

      <button
        onClick={onNext}
        className="w-full py-2.5 rounded-xl bg-gray-800 text-white text-sm font-medium hover:bg-gray-700 transition"
      >
        Next word →
      </button>
    </div>
  );
}
