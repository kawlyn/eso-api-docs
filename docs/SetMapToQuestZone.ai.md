+++
title = "SetMapToQuestZone"
api_version = "101051"
category = "General"
+++

# SetMapToQuestZone

Sets the map view to the zone of the specified quest.

## Signature

```lua
SetMapToQuestZone(luaindex questIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| questIndex | luaindex | The index of the quest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setMapResult | SetMapResultCode | The result of the map setting operation. |

## Example

```lua
local result = SetMapToQuestZone(questIndex)
if result ~= SET_MAP_RESULT_FAILED then
    -- Map successfully set to quest zone
end
