import React, { useState } from 'react';
import { Upload, Leaf, CheckCircle, Info, Heart, AlertTriangle } from 'lucide-react';

interface DiseaseResult {
  name: string;
  confidence: number;
  description: string;
}

interface HealthyResult {
  planteName: string;
  confidence: number;
}

export default function DetectionPage() {
    const [image, setImage] = useState<File | null>(null);
    const [imageUrl, setImageUrl] = useState<string | null>(null);
    const [result, setResult] = useState<DiseaseResult | null>(null);
    const [isNotMalade, setIsNotMalade] = useState(false);
    const [healthyPlante, setHealthyPlante] = useState<HealthyResult | null>(null);
    const [showDescription, setShowDescription] = useState(false);
    const [isAnalyzing, setIsAnalyzing] = useState(false);

    const handleImageUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files?.[0];
        if (file) {
            setImage(file);
            setImageUrl(URL.createObjectURL(file));
            setResult(null);
            setHealthyPlante(null);
            setIsNotMalade(false);
            setShowDescription(false);
        }
    };

    const analyzeImage = async () => {
        if (!image) return;
        
        setIsAnalyzing(true);
        setResult(null);
        setHealthyPlante(null);
        setIsNotMalade(false);
        
        try {
            const ImageForm = new FormData();
            ImageForm.append("planteImage", image);

            const response = await fetch("http://localhost:8000/maladie/prediction", {
                method: "POST",
                body: ImageForm
            });

            const data = await response.json();
            console.log(data);

            if (data.malade) {
                const maladieResult: DiseaseResult = {
                    name: data.maladieName,
                    confidence: data.precision,
                    description: data.description
                };
                setResult(maladieResult);
                console.log(maladieResult)
                setIsNotMalade(false);
            } else {
                const healthyResult: HealthyResult = {
                    planteName: data.planteName,
                    confidence: data.precision,
                };
                console.log(healthyResult)
                setHealthyPlante(healthyResult);
                setIsNotMalade(true);
            }
            
        } catch (error) {
            console.error("Erreur lors de l'analyse:", error);
        } finally {
            setIsAnalyzing(false);
        }
    };

    return (
        <div className="min-h-screen bg-gradient-to-br from-green-50 via-emerald-50 to-teal-50">
            <div className="container mx-auto px-4 py-8 max-w-5xl">
                {/* Header */}
                <div className="text-center mb-12">
                    <div className="flex items-center justify-center mb-4">
                        <Leaf className="w-12 h-12 text-green-600 mr-3" />
                        <h1 className="text-4xl font-bold text-gray-800">
                            Détection des Maladies des Plantes
                        </h1>
                    </div>
                    <p className="text-gray-600 text-lg">
                        Analysez vos plantes pour identifier les maladies rapidement et efficacement
                    </p>
                </div>

                {/* Upload Section */}
                <div className="bg-white rounded-2xl shadow-xl p-8 mb-8">
                    <div className="mb-6">
                        <label className="block text-sm font-semibold text-gray-700 mb-3">
                            Télécharger une Image de Plante
                        </label>
                        <div className="relative">
                            <input
                                type="file"
                                accept="image/*"
                                onChange={handleImageUpload}
                                className="hidden"
                                id="image-upload"
                            />
                            <label
                                htmlFor="image-upload"
                                className="flex flex-col items-center justify-center w-full h-64 border-2 border-dashed border-green-300 rounded-xl cursor-pointer bg-green-50 hover:bg-green-100 transition-colors"
                            >
                                {imageUrl ? (
                                    <img src={imageUrl} alt="Uploaded" className="h-full w-full object-contain rounded-xl" />
                                ) : (
                                    <div className="flex flex-col items-center">
                                        <Upload className="w-16 h-16 text-green-500 mb-4" />
                                        <p className="text-lg font-medium text-gray-700">
                                            Cliquez pour télécharger une image
                                        </p>
                                        <p className="text-sm text-gray-500 mt-2">
                                            PNG, JPG jusqu'à 10MB
                                        </p>
                                    </div>
                                )}
                            </label>
                        </div>
                    </div>

                    {image && (
                        <button
                            onClick={analyzeImage}
                            disabled={isAnalyzing}
                            className="w-full bg-green-600 hover:bg-green-700 text-white font-semibold py-4 px-6 rounded-xl transition-colors disabled:bg-gray-400 disabled:cursor-not-allowed flex items-center justify-center"
                        >
                            {isAnalyzing ? (
                                <>
                                    <div className="animate-spin rounded-full h-5 w-5 border-b-2 border-white mr-3"></div>
                                    Analyse en cours...
                                </>
                            ) : (
                                'Analyser la Plante'
                            )}
                        </button>
                    )}
                </div>

                {/* Results Section - Plante Malade */}
                {result && !isNotMalade && (
                    <div className="bg-white rounded-2xl shadow-xl p-8 animate-fadeIn">
                        <div className="flex items-center mb-6">
                            <AlertTriangle className="w-8 h-8 text-orange-600 mr-3" />
                            <h2 className="text-2xl font-bold text-gray-800">Maladie Détectée</h2>
                        </div>

                        <div className="grid md:grid-cols-2 gap-6 mb-6">
                            {/* Disease Name */}
                            <div className="bg-gradient-to-br from-orange-50 to-red-50 rounded-xl p-6 border border-orange-200">
                                <p className="text-sm font-medium text-gray-600 mb-2">Maladie Détectée</p>
                                <p className="text-2xl font-bold text-gray-800">{result.name}</p>
                            </div>

                            {/* Confidence */}
                            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 rounded-xl p-6 border border-blue-200">
                                <p className="text-sm font-medium text-gray-600 mb-2">Niveau de Confiance</p>
                                <div className="flex items-end">
                                    <p className="text-4xl font-bold text-blue-600">{result.confidence}%</p>
                                </div>
                                <div className="w-full bg-gray-200 rounded-full h-3 mt-3">
                                    <div
                                        className="bg-blue-600 h-3 rounded-full transition-all"
                                        style={{ width: `${result.confidence}%` }}
                                    ></div>
                                </div>
                            </div>
                        </div>

                        {/* Description Toggle */}
                        <div className="border-t border-gray-200 pt-6">
                            <button
                                onClick={() => setShowDescription(!showDescription)}
                                className="flex items-center text-green-700 hover:text-green-800 font-semibold transition-colors"
                            >
                                <Info className="w-5 h-5 mr-2" />
                                {showDescription ? 'Masquer la Description' : 'Voir la Description'}
                            </button>

                            {showDescription && (
                                <div className="mt-4 p-6 bg-gray-50 rounded-xl border border-gray-200 animate-fadeIn">
                                    <h3 className="font-semibold text-gray-800 mb-3 text-lg">
                                        À propos de cette maladie
                                    </h3>
                                    <p className="text-gray-700 leading-relaxed whitespace-pre-line">
                                        {result.description}
                                    </p>
                                </div>
                            )}
                        </div>
                    </div>
                )}

                {/* Results Section - Plante Saine */}
                {isNotMalade && healthyPlante && (
                    <div className="bg-white rounded-2xl shadow-xl p-8 animate-fadeIn">
                        <div className="flex items-center mb-6">
                            <Heart className="w-8 h-8 text-green-600 mr-3" />
                            <h2 className="text-2xl font-bold text-gray-800">Plante en Bonne Santé</h2>
                        </div>

                        <div className="bg-gradient-to-br from-green-50 to-emerald-50 rounded-xl p-8 border-2 border-green-300 mb-6">
                            <div className="flex items-center justify-center mb-4">
                                <CheckCircle className="w-16 h-16 text-green-600" />
                            </div>
                            <p className="text-center text-xl font-semibold text-gray-800 mb-2">
                                Aucune maladie détectée !
                            </p>
                            <p className="text-center text-gray-600">
                                Votre plante semble être en bonne santé
                            </p>
                        </div>

                        <div className="grid md:grid-cols-2 gap-6">
                            {/* Plant Name */}
                            <div className="bg-gradient-to-br from-green-50 to-emerald-50 rounded-xl p-6 border border-green-200">
                                <p className="text-sm font-medium text-gray-600 mb-2">Type de Plante</p>
                                <p className="text-2xl font-bold text-gray-800">{healthyPlante.planteName}</p>
                            </div>

                            {/* Confidence */}
                            <div className="bg-gradient-to-br from-blue-50 to-cyan-50 rounded-xl p-6 border border-blue-200">
                                <p className="text-sm font-medium text-gray-600 mb-2">Niveau de Confiance</p>
                                <div className="flex items-end">
                                    <p className="text-4xl font-bold text-blue-600">{healthyPlante.confidence}%</p>
                                </div>
                                <div className="w-full bg-gray-200 rounded-full h-3 mt-3">
                                    <div
                                        className="bg-green-600 h-3 rounded-full transition-all"
                                        style={{ width: `${healthyPlante.confidence}%` }}
                                    ></div>
                                </div>
                            </div>
                        </div>

                        <div className="mt-6 p-4 bg-green-50 rounded-lg border border-green-200">
                            <p className="text-sm text-gray-700">
                                <strong>Conseil :</strong> Continuez à bien entretenir votre plante en maintenant 
                                un arrosage régulier et une exposition appropriée à la lumière.
                            </p>
                        </div>
                    </div>
                )}
            </div>

            <style>{`
                @keyframes fadeIn {
                    from {
                        opacity: 0;
                        transform: translateY(10px);
                    }
                    to {
                        opacity: 1;
                        transform: translateY(0);
                    }
                }
                .animate-fadeIn {
                    animation: fadeIn 0.5s ease-out;
                }
            `}</style>
        </div>
    );
}

