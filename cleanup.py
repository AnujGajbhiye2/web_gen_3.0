#!/usr/bin/env python3
"""
Cleanup script for Web-Gen 3.0
Deletes generated files to start fresh:
- All files in cursor_prompts/ directory
- data/design_handoff.md
- data/tech_blueprint.md
"""

import os
import sys
from pathlib import Path

def cleanup():
    """Clean up generated files."""
    
    # Get the project root directory
    script_dir = Path(__file__).parent.absolute()
    project_root = script_dir
    
    print("🧹 Web-Gen 3.0 Cleanup Script")
    print("=" * 50)
    
    deleted_count = 0
    errors = []
    
    # 1. Clean cursor_prompts directory
    cursor_prompts_dir = project_root / "cursor_prompts"
    if cursor_prompts_dir.exists() and cursor_prompts_dir.is_dir():
        print(f"\n📁 Cleaning cursor_prompts/ directory...")
        try:
            files_in_dir = list(cursor_prompts_dir.glob("*"))
            for file_path in files_in_dir:
                if file_path.is_file():
                    try:
                        file_path.unlink()
                        print(f"   ✅ Deleted: {file_path.name}")
                        deleted_count += 1
                    except Exception as e:
                        error_msg = f"   ❌ Failed to delete {file_path.name}: {e}"
                        print(error_msg)
                        errors.append(error_msg)
        except Exception as e:
            error_msg = f"   ❌ Error accessing cursor_prompts directory: {e}"
            print(error_msg)
            errors.append(error_msg)
    else:
        print(f"\n📁 cursor_prompts/ directory not found (skipping)")
    
    # 2. Delete design_handoff.md
    design_handoff = project_root / "data" / "design_handoff.md"
    if design_handoff.exists() and design_handoff.is_file():
        try:
            design_handoff.unlink()
            print(f"\n✅ Deleted: data/design_handoff.md")
            deleted_count += 1
        except Exception as e:
            error_msg = f"❌ Failed to delete data/design_handoff.md: {e}"
            print(error_msg)
            errors.append(error_msg)
    else:
        print(f"\n📄 data/design_handoff.md not found (skipping)")
    
    # 3. Delete tech_blueprint.md
    tech_blueprint = project_root / "data" / "tech_blueprint.md"
    if tech_blueprint.exists() and tech_blueprint.is_file():
        try:
            tech_blueprint.unlink()
            print(f"✅ Deleted: data/tech_blueprint.md")
            deleted_count += 1
        except Exception as e:
            error_msg = f"❌ Failed to delete data/tech_blueprint.md: {e}"
            print(error_msg)
            errors.append(error_msg)
    else:
        print(f"📄 data/tech_blueprint.md not found (skipping)")
    
    # Summary
    print("\n" + "=" * 50)
    print(f"📊 Summary:")
    print(f"   Files deleted: {deleted_count}")
    if errors:
        print(f"   Errors: {len(errors)}")
        print("\n⚠️  Errors encountered:")
        for error in errors:
            print(f"   {error}")
    else:
        print("   ✅ No errors")
    
    print("\n✨ Cleanup complete!")
    return len(errors) == 0

if __name__ == "__main__":
    try:
        success = cleanup()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\n⚠️  Cleanup interrupted by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
