+++
title = "GetCyrodiilMapIndex"
api_version = "101051"
category = "General"
+++

# GetCyrodiilMapIndex

Returns the map index for Cyrodiil.

## Signature

```lua
GetCyrodiilMapIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex:nilable | The map index for Cyrodiil. |

## Example

```lua
local cyrodiilIndex = GetCyrodiilMapIndex()
if currentMapIndex == cyrodiilIndex then
    -- logic
end
