+++
title = "GetNumHeraldryCrestStyles"
api_version = "101051"
category = "General"
+++

# GetNumHeraldryCrestStyles

Returns the number of heraldry crest styles available for a specific category.

## Signature

```lua
GetNumHeraldryCrestStyles(luaindex categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the heraldry crest category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numStyles | integer | The number of heraldry crest styles in the specified category. |

## Example

```lua
local categoryIndex = 1
local numStyles = GetNumHeraldryCrestStyles(categoryIndex)
