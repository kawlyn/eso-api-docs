+++
title = "GetFirstKnownItemStyleId"
api_version = "101051"
category = "General"
+++

# GetFirstKnownItemStyleId

Returns the ID of the first known item style for a given crafting pattern index.

## Signature

```lua
GetFirstKnownItemStyleId(luaindex patternIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patternIndex | luaindex | The crafting pattern index to check for known styles. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStyleId | integer:nilable | The ID of the first known item style, or nil if no styles are known. |

## Example

```lua
local itemStyleId = GetFirstKnownItemStyleId(patternIndex)
