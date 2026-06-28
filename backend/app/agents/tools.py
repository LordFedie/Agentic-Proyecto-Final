from app.services.catalog.keyboard_catalog import KeyboardCatalogService
from app.services.midi.song_service import SongLibraryService
from app.services.rag.retriever import PianoKnowledgeRetriever
from app.services.web_search import WebSearchService

knowledge_retriever = PianoKnowledgeRetriever()
catalog_service = KeyboardCatalogService()
song_library = SongLibraryService()
web_search_service = WebSearchService()


def retrieve_piano_knowledge(query: str, limit: int = 4) -> dict:
    """Search the local pedagogical corpus and manuals."""
    return knowledge_retriever.search(query=query, limit=limit)


def get_keyboard_specs(model_name: str) -> dict:
    """Return structured keyboard specifications from the local catalog."""
    return catalog_service.find_model(model_name)


def search_keyboard_on_web(model_name: str) -> dict:
    """Search the web when a keyboard model is missing in the local catalog."""
    return web_search_service.search_keyboard_model(model_name)


def list_available_songs() -> dict:
    """List the available MIDI songs in local storage."""
    return {"songs": song_library.list_songs()}


def get_song_metadata(song_id: str) -> dict:
    """Return metadata for a local MIDI song."""
    return song_library.get_song(song_id)
