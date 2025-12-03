# Repository-Specific Documentation Storage

## Summary

Documentation is now stored in **repo-specific folders** to organize outputs by repository URL.

## 📁 Folder Structure

```
docs/
├── repo-name-1/
│   └── documentation.mdx
├── repo-name-2/
│   └── documentation.mdx
└── another-repo/
    └── documentation.mdx
```

## 🔧 Implementation

### 1. Repository Name Extraction

Both the flow and main.py extract the repository name from the GitHub URL using the same logic:

- Removes `/tree/branch/path` from URLs
- Extracts repository name from base URL
- Creates safe folder name (removes special characters, keeps alphanumeric, `-`, `_`)

**Example:**
- URL: `https://github.com/user/my-repo.git/tree/main/subdir`
- Extracted: `my-repo`
- Safe folder: `my-repo` (if no special chars needed)

### 2. Documentation Storage (`documentation_flow_optimized.py`)

**Flow Step: `generate_docs`**
- Creates folder: `docs/{safe_repo_name}/`
- Saves file: `docs/{safe_repo_name}/documentation.mdx`
- Stores full path in state: `self.state.docs`

**Changes:**
- Added `repo_name: str` to `DocumentationState`
- Store `repo_name` during `clone_repo` step
- Create repo-specific folder during `generate_docs` step

### 3. Documentation Retrieval (`main.py`)

**Function: `run_documentation_pipeline`**
- Extracts repo name using `get_repo_name_from_url()`
- Looks for docs in: `docs/{repo_name}/`
- Reads all `.mdx` files from that folder
- Combines and returns markdown

**New Helper Function:**
```python
def get_repo_name_from_url(repo_url: str) -> str:
    """Extract repository name from GitHub URL and create safe folder name."""
    # Parses URL, extracts repo name, creates safe folder name
    return safe_repo_name
```

## ✅ Benefits

1. **Organization**: Each repository has its own docs folder
2. **No Conflicts**: Multiple repos can be documented without overwriting
3. **History**: Previous documentation remains accessible
4. **Clean Structure**: Easy to find docs for specific repositories

## 📝 Example

**Input URL:**
```
https://github.com/Shubhamsaboo/awesome-llm-apps.git
```

**Generated Structure:**
```
docs/
└── awesome-llm-apps/
    └── documentation.mdx
```

**Output Path:**
```
docs/awesome-llm-apps/documentation.mdx
```

## 🔍 File Changes

### Modified Files:

1. **`documentation_flow_optimized.py`**
   - Added `repo_name: str` to `DocumentationState`
   - Store repo name during clone step
   - Save docs in `docs/{repo_name}/` folder

2. **`main.py`**
   - Added `get_repo_name_from_url()` helper function
   - Updated `run_documentation_pipeline()` to look in repo-specific folder

## 🚀 Usage

No changes required in API calls. The system automatically:
1. Extracts repo name from URL
2. Creates/uses repo-specific folder
3. Stores documentation there
4. Retrieves from the same location

**API Call (unchanged):**
```json
POST /generate-docs
{
  "repo_url": "https://github.com/user/repo.git"
}
```

**Documentation stored at:**
```
docs/repo/documentation.mdx
```

---

**Status**: ✅ Implementation complete and ready for use

