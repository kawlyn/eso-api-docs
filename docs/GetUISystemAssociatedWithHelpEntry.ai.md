+++
title = "GetUISystemAssociatedWithHelpEntry"
api_version = "101051"
category = "General"
+++

# GetUISystemAssociatedWithHelpEntry

Returns the UISystem associated with a specific help entry index within a help category index.

## Signature

```lua
GetUISystemAssociatedWithHelpEntry(*luaindex* _helpCategoryIndex_, *luaindex* _helpIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex | The index of the help category. |
| helpIndex | luaindex | The index of the help entry within the category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| uiSystem | [UISystem|#UISystem] | The UISystem associated with the help entry. |

## Example

```lua
local systemFilters = { "HelpSystem", "InventorySystem" }
local helpCategoryIndex = 1
local helpIndex = 1
local uiSystem = GetUISystemAssociatedWithHelpEntry(helpCategoryIndex, helpIndex)
if not ZO_IsElementInNumericallyIndexedTable(systemFilters, uiSystem) then
    print("System not in filter")
end
