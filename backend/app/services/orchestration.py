from app.services.catalog.keyboard_catalog import KeyboardCatalogService
from app.services.midi.song_service import SongLibraryService
from app.services.rag.retriever import PianoKnowledgeRetriever
from app.services.web_search import WebSearchService


class LocalOrchestrationService:
    """
    Transitional orchestration layer.

    This gives the frontend a stable API now while we keep the route ready for
    a later swap to the real ADK runtime.
    """

    def __init__(self) -> None:
        self.catalog_service = KeyboardCatalogService()
        self.song_service = SongLibraryService()
        self.knowledge_retriever = PianoKnowledgeRetriever()
        self.web_search = WebSearchService()

    def answer(self, message: str) -> tuple[str, str, list[str]]:
        route = self._detect_route(message)
        if route == "keyboard_expert":
            return self._answer_keyboard_question(message)
        if route == "practice_coach":
            return self._answer_practice_question()
        return self._answer_tutor_question(message)

    @staticmethod
    def _detect_route(message: str) -> str:
        return detect_route(message)

    def _answer_keyboard_question(self, message: str) -> tuple[str, str, list[str]]:
        model_guess = self._extract_model_name(message)
        result = self.catalog_service.find_model(model_guess)
        if result["found"]:
            item = result["item"]
            response = (
                f"En el catalogo local encontre el {item['brand']} {item['model']}. "
                f"Tiene {item['keys']} teclas, accion {item['action']} y MIDI USB: "
                f"{'si' if item['midi_usb'] else 'no'}. Recomendado para {item['recommended_for']}."
            )
            return response, "keyboard_expert", [f"catalog:{item['model']}"]

        web_fallback = self.web_search.search_keyboard_model(model_guess)
        if web_fallback.get("enabled"):
            response = (
                f"No encontre {model_guess} en el catalogo local. "
                "La busqueda web esta habilitada, pero el conector todavia no esta implementado."
            )
            return response, "keyboard_expert", ["web_search:pending"]

        similar_results = result.get("similar_results", [])
        if similar_results:
            names = ", ".join(f"{item['brand']} {item['model']}" for item in similar_results)
            response = (
                f"No encontre el modelo exacto {model_guess}. "
                f"En el catalogo local hay modelos parecidos: {names}."
            )
            return response, "keyboard_expert", ["catalog:similar_results"]

        response = (
            f"No encontre informacion local para {model_guess}. "
            "Cuando conectemos el proveedor web, este flujo podra buscar especificaciones online."
        )
        return response, "keyboard_expert", ["catalog:not_found"]

    def _answer_practice_question(self) -> tuple[str, str, list[str]]:
        songs = self.song_service.list_songs()
        if not songs:
            return (
                "Todavia no hay canciones MIDI cargadas. Puedes empezar agregando archivos .mid en backend/data/songs.",
                "practice_coach",
                ["songs:empty"],
            )
        names = ", ".join(song["id"] for song in songs[:5])
        return (
            f"Ya hay canciones disponibles para practicar. Algunas son: {names}.",
            "practice_coach",
            ["songs:list"],
        )

    def _answer_tutor_question(self, message: str) -> tuple[str, str, list[str]]:
        retrieval = self.knowledge_retriever.search(query=message, limit=3)
        results = retrieval.get("results", [])
        if results:
            first = results[0]
            snippet = first["document"][:280].replace("\n", " ").strip()
            source = first.get("metadata", {}).get("source", "documento")
            response = (
                "En la base pedagogica encontre una referencia relacionada. "
                f"Fuente: {source}. Resumen util: {snippet}"
            )
            return response, "tutor", [f"rag:{source}"]

        response = (
            "Aun no hay contenido indexado en la base pedagogica. "
            "Cuando agregues libros PDF en backend/data/documents y ejecutes el indexador, "
            "el tutor podra responder con apoyo documental."
        )
        return response, "tutor", ["rag:empty"]

    @staticmethod
    def _extract_model_name(message: str) -> str:
        cleaned = message.replace("?", " ").replace(",", " ").strip()
        tokens = [token for token in cleaned.split() if len(token) > 1]
        return " ".join(tokens[-2:]) if len(tokens) >= 2 else cleaned


def detect_route(message: str) -> str:
    lowered = message.lower()
    if any(token in lowered for token in ("teclado", "yamaha", "casio", "roland", "korg")):
        return "keyboard_expert"
    if any(token in lowered for token in ("practica", "tempo", "errores", "precision", "midi")):
        return "practice_coach"
    return "tutor"
