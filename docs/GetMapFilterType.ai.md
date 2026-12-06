+++
title = "GetMapFilterType"
api_version = "101051"
category = "General"
+++

# GetMapFilterType

Returns the current map filter type, such as standard, Cyrodiil, or Battleground.

## Signature

```lua
GetMapFilterType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mapFilterType | MapFilterType | The current map filter type. |

## Example

```lua
local mapFilterType = GetMapFilterType()
if mapFilterType == MAP_FILTER_TYPE_STANDARD then
    -- Handle standard map
end
