+++
title = "DoesPlatformSupportSpatialSound"
api_version = "101051"
category = "General"
+++

# DoesPlatformSupportSpatialSound

Checks if the current platform supports spatial sound.

## Signature

```lua
DoesPlatformSupportSpatialSound()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSpatialSoundSupported | bool | Returns true if the platform supports spatial sound, otherwise false. |

## Example

```lua
if DoesPlatformSupportSpatialSound() then
    print("Spatial sound is supported on this platform.")
end
