+++
title = "PlayLootSound"
api_version = "101051"
category = "General"
+++

# PlayLootSound

Plays a loot sound based on the provided audio model type and loot window state.

## Signature

```lua
PlayLootSound(audioModelType, closeLootWindow)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| audioModelType | integer | The audio model type identifier. |
| closeLootWindow | bool | Determines if the loot window should close. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local isMonster = IsGameCameraInteractableUnitMonster()
if isMonster then
    local audioModelType, audioModelMaterial, audioModelSize = GetGameCameraInteractableUnitAudioInfo()
    PlayLootSound(audioModelType, isOpen)
end
