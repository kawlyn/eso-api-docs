+++
title = "GetNumHelpEntriesWithinCategory"
api_version = "101051"
category = "General"
+++

# GetNumHelpEntriesWithinCategory

Returns the number of help entries within the specified help category index.

## Signature

```lua
GetNumHelpEntriesWithinCategory(*luaindex* _helpCategoryIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex | The index of the help category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numHelpEntries | integer | The number of help entries in the specified category. |

## Example

```lua
for helpCategoryIndex = 1, GetNumHelpCategories() do
    for helpIndex = 1, GetNumHelpEntriesWithinCategory(helpCategoryIndex) do
        local helpId = GetHelpId(helpCategoryIndex, helpIndex)
        -- Process help entry
    end
end
