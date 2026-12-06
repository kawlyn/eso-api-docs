+++
title = "GetUnitActiveMundusStoneBuffIndices"
api_version = "101051"
category = "General"
+++

# GetUnitActiveMundusStoneBuffIndices

Returns the indices of the active Mundus Stone buffs for the specified unit.

## Signature

```lua
GetUnitActiveMundusStoneBuffIndices(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check for active Mundus Stone buffs. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mundusStoneBuffIndex | luaindex | The indices of the active Mundus Stone buffs. |

## Example

```lua
local activeMundusStoneBuffIndices = { GetUnitActiveMundusStoneBuffIndices("player") }
for _, buffIndex in ipairs(activeMundusStoneBuffIndices) do
    local _, _, _, _, _, _, _, _, _, _, abilityId = GetUnitBuffInfo("player", buffIndex)
end
