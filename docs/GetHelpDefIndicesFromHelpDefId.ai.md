+++
title = "GetHelpDefIndicesFromHelpDefId"
api_version = "101051"
category = "General"
+++

# GetHelpDefIndicesFromHelpDefId

Returns the category and index for a given help definition ID.

## Signature

```lua
GetHelpDefIndicesFromHelpDefId(*integer* _helpId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| helpId | integer | The help definition ID to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| helpCategoryIndex | luaindex:nilable | The category index of the help definition. |
| helpIndex | luaindex:nilable | The index of the help definition. |

## Example

```lua
local helpCategoryIndex, helpIndex = GetHelpDefIndicesFromHelpDefId(referenceData)
