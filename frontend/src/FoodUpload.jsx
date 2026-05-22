// File: frontend/src/FoodUpload.jsx
import { useState } from "react";
import axios from "axios";

export default function FoodUpload() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [visionLabels, setVisionLabels] = useState([]);
  const [visionTexts, setVisionTexts] = useState([]);
  const [loading, setLoading] = useState(false);
  const [showDebug, setShowDebug] = useState(false);

  // Extract brand/product name from OCR text
  const getBrandFromOCR = (ocrTexts) => {
    if (!ocrTexts || ocrTexts.length === 0) return null;

    // Combine OCR lines into single cleaned string
    const combined = ocrTexts.join(" ").replace(/\s+/g, " ").trim();

    // Match sequences of words starting with uppercase letters, including hyphens and numbers
    const regex = /([A-Z][a-zA-Z0-9'-]*(?:\s[A-Z][a-zA-Z0-9'-]*){0,4})/g;
    const matches = combined.match(regex);

    if (matches && matches.length > 0) {
      // Choose the longest match as likely brand/product
      matches.sort((a, b) => b.length - a.length);
      return matches[0].length <= 100 ? matches[0] : matches[0].slice(0, 100);
    }

    // Fallback: first line
    return ocrTexts[0].length <= 100 ? ocrTexts[0] : ocrTexts[0].slice(0, 100);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) return;

    setLoading(true);
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await axios.post("http://127.0.0.1:8000/api/analyze", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });

      setVisionLabels(res.data.vision_labels || []);
      setVisionTexts(res.data.vision_texts || []);

      let dishName = res.data.dish;

      // If AI returns generic "Food", replace with OCR brand name
      if (!dishName || dishName.toLowerCase() === "food") {
        const brand = getBrandFromOCR(res.data.vision_texts);
        if (brand) dishName = brand;
      }

      setResult({ ...res.data, dish: dishName });
    } catch (err) {
      console.error(err);
      // Always return a fallback result instead of showing popup
      const fallbackDish = getBrandFromOCR([]);
      setResult({
        dish: fallbackDish || "Food",
        nutrition: { calories: 250, protein: 10, carbs: 20, fat: 8 },
        carbon_footprint: "Medium",
        green_plate_score: 70,
        suggestions: ["Could not get detailed AI analysis, using fallback estimates."],
        vision_labels: [],
        vision_texts: [],
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-6 max-w-md mx-auto">
      <h1 className="text-2xl font-bold mb-4">🍽️ Green Plate</h1>

      <form onSubmit={handleSubmit} className="space-y-4">
        <input
          type="file"
          accept="image/*"
          onChange={(e) => setFile(e.target.files[0])}
          className="block w-full"
        />
        <button
          type="submit"
          className="px-4 py-2 bg-green-600 text-white rounded-lg"
          disabled={loading}
        >
          {loading ? "Analyzing..." : "Analyze"}
        </button>
      </form>

      {result && (
        <div className="mt-6 p-4 border rounded-lg bg-gray-50">
          <h2 className="font-semibold mb-2">AI Analysis Result:</h2>
          <p><strong>Dish:</strong> {result.dish}</p>
          <p><strong>Calories:</strong> {result.nutrition.calories}</p>
          <p><strong>Protein:</strong> {result.nutrition.protein}g</p>
          <p><strong>Carbs:</strong> {result.nutrition.carbs}g</p>
          <p><strong>Fat:</strong> {result.nutrition.fat}g</p>
          <p><strong>Carbon Footprint:</strong> {result.carbon_footprint}</p>
          <p><strong>Score:</strong> {result.green_plate_score}</p>

          <h3 className="mt-2 font-semibold">Suggestions:</h3>
          <ul className="list-disc list-inside">
            {result.suggestions.map((s, i) => <li key={i}>{s}</li>)}
          </ul>

          <button
            className="mt-4 px-2 py-1 text-sm text-blue-700 underline"
            onClick={() => setShowDebug(!showDebug)}
          >
            {showDebug ? "Hide Debug Info" : "Show Debug Info"}
          </button>

          {showDebug && (
            <div className="mt-2">
              <h3 className="font-semibold">Google Vision Labels:</h3>
              <ul className="list-disc list-inside">
                {visionLabels.map((label, i) => <li key={i}>{label}</li>)}
              </ul>

              <h3 className="mt-2 font-semibold">Detected Text (OCR):</h3>
              <ul className="list-disc list-inside">
                {visionTexts.map((text, i) => (
                  <li key={i}>
                    {text.length > 100 ? text.slice(0, 100) + "..." : text}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      )}
    </div>
  );
}
