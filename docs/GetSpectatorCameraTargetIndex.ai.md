+++
title = "GetSpectatorCameraTargetIndex"
api_version = "101051"
category = "General"
+++

# GetSpectatorCameraTargetIndex

Returns the index of the unit currently being spectated.

## Signature

```lua
GetSpectatorCameraTargetIndex()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the unit currently being spectated. |

## Example

```lua
local currentSpectatorIndex = GetSpectatorCameraTargetIndex()
local spectatedPlayerName = self.control:GetNamedChild("SpectatorPlayerName")
spectatedPlayerName:SetText(GetSpectatableUnitName(currentSpectatorIndex))
