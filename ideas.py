"""
Project Ideas Tracker - A simple CLI tool to manage project ideas.
"""

import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ideas.json")


def load_ideas():
    """Load ideas from the JSON data file."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_ideas(ideas):
    """Save ideas to the JSON data file."""
    with open(DATA_FILE, "w") as f:
        json.dump(ideas, f, indent=2)


def add_idea(title, description="", tags=None):
    """Add a new project idea."""
    ideas = load_ideas()
    idea = {
        "id": len(ideas) + 1,
        "title": title,
        "description": description,
        "tags": tags or [],
        "status": "new",
    }
    ideas.append(idea)
    save_ideas(ideas)
    return idea


def list_ideas():
    """List all project ideas."""
    ideas = load_ideas()
    if not ideas:
        print("No ideas yet. Add one with: python ideas.py add 'My Idea'")
        return
    for idea in ideas:
        status = idea.get("status", "new")
        tags = ", ".join(idea.get("tags", []))
        tag_str = f" [{tags}]" if tags else ""
        print(f"  {idea['id']}. [{status}] {idea['title']}{tag_str}")
        if idea.get("description"):
            print(f"     {idea['description']}")


# TODO: Implement a search function that filters ideas by title or tag
# It should accept a query string and return matching ideas.


def delete_idea(idea_id):
    """Delete a project idea by its ID."""
    ideas = load_ideas()
    updated = [idea for idea in ideas if idea["id"] != idea_id]
    if len(updated) == len(ideas):
        print(f"Error: No idea found with ID {idea_id}.")
        return False
    save_ideas(updated)
    return True


# TODO: Implement a function to update the status of an idea
# Valid statuses: "new", "in_progress", "done", "archived"


def main():
    import sys

    if len(sys.argv) < 2:
        print("Project Ideas Tracker")
        print("Usage:")
        print("  python ideas.py list              - List all ideas")
        print("  python ideas.py add 'title'       - Add a new idea")
        print("  python ideas.py search 'query'    - Search ideas")
        print("  python ideas.py delete <id>        - Delete an idea")
        print("  python ideas.py status <id> <status> - Update idea status")
        return

    command = sys.argv[1]

    if command == "list":
        list_ideas()
    elif command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide an idea title.")
            return
        title = sys.argv[2]
        desc = sys.argv[3] if len(sys.argv) > 3 else ""
        idea = add_idea(title, desc)
        print(f"Added idea #{idea['id']}: {idea['title']}")
    elif command == "search":
        print("Search is not yet implemented.")
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Please provide an idea ID.")
            return
        try:
            idea_id = int(sys.argv[2])
        except ValueError:
            print("Error: ID must be a number.")
            return
        if delete_idea(idea_id):
            print(f"Deleted idea #{idea_id}.")
    elif command == "status":
        print("Status update is not yet implemented.")
    else:
        print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()
