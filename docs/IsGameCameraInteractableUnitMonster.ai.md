+++
title = "IsGameCameraInteractableUnitMonster"
api_version = "101051"
category = "General"
+++

# IsGameCameraInteractableUnitMonster

Checks whether the interactable unit currently in the game camera is a monster.

## Signature

```lua
IsGameCameraInteractableUnitMonster()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnitMonster | bool | Returns true if the interactable unit is a monster, otherwise returns false. |

## Example

```lua
local isMonster = IsGameCameraInteractableUnitMonster()

if isMonster then
    local audioModelType, audioModelMaterial, audioModelSize = GetGameCameraInteractableUnitAudioInfo()
    PlayLootSound(audioModelType, isOpen)
end
