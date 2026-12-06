+++
title = "LeaveBattleground"
api_version = "101051"
category = "General"
+++

# LeaveBattleground

Exits the current battleground match.

## Signature

```lua
LeaveBattleground()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function OnLeavePressed()
    if IsSceneShowing("BattlegroundScene") then
        PlaySound(SOUNDS.BATTLEGROUND_LEAVE_MATCH)
        LeaveBattleground()
    end
end
