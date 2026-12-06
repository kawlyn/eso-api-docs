+++
title = "GetNumHeraldryColors"
api_version = "101051"
category = "General"
+++

# GetNumHeraldryColors

Returns the total number of heraldry colors available.

## Signature

```lua
GetNumHeraldryColors()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numColors | integer | The total number of heraldry colors. |

## Example

```lua
for i = 1, GetNumHeraldryColors() do
    local colorName, hueCategory, r, g, b, sortKey = GetHeraldryColorInfo(i)
end
