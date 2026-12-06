+++
title = "GetNumHeraldryBackgroundStyles"
api_version = "101051"
category = "General"
+++

# GetNumHeraldryBackgroundStyles

Returns the number of heraldry background styles available for a specific category index.

## Signature

```lua
GetNumHeraldryBackgroundStyles(luaindex categoryIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| categoryIndex | luaindex | The index of the heraldry background category. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numStyles | integer | The number of background styles available for the specified category. |

## Example

```lua
local count = GetNumHeraldryBackgroundStyles(self.viewBackgroundCategory)
