+++
title = "IsGameCameraPreferredTargetValid"
api_version = "101051"
category = "General"
+++

# IsGameCameraPreferredTargetValid

Checks whether the preferred target for the game camera is valid.

## Signature

```lua
IsGameCameraPreferredTargetValid()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| valid | bool | None |

## Example

```lua
if IsGameCameraPreferredTargetValid() then
    ClearGameCameraPreferredTarget()
end
