import argparse
import json

from app.services.rag.ingestion import DocumentIngestionService


def main() -> None:
    parser = argparse.ArgumentParser(description="Index local pedagogical and manual documents.")
    parser.add_argument(
        "--pretty",
        action="store_true",
        help="Print the indexing manifest as formatted JSON.",
    )
    args = parser.parse_args()

    ingestion_service = DocumentIngestionService()
    manifest = ingestion_service.rebuild_index()

    if args.pretty:
        print(json.dumps(manifest, ensure_ascii=True, indent=2))
    else:
        print(
            f"Indexed {manifest['documents_indexed']} documents into "
            f"{manifest['chunks_indexed']} chunks using {manifest['embedding_model']}."
        )


if __name__ == "__main__":
    main()
