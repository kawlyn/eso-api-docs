+++
title = "DoesCurrentMapMatchMapForPlayerLocation"
api_version = "101051"
category = "General"
+++

# DoesCurrentMapMatchMapForPlayerLocation

Checks whether the current map matches the map associated with the player's location.

## Signature

```lua
DoesCurrentMapMatchMapForPlayerLocation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| matches | bool | None |

## Example

```lua
if DoesCurrentMapMatchMapForPlayerLocation() and IsGroupMemberInSameWorldAsPlayer(groupTag) and (isInDungeon or isInHouse) then
    -- logic
end
