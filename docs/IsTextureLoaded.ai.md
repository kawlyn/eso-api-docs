+++
title = "IsTextureLoaded"
api_version = "101051"
category = "General"
+++

# IsTextureLoaded

Checks whether a texture is fully loaded into memory.

## Signature

```lua
IsTextureLoaded()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| loaded | bool | `true` if the texture is fully loaded, otherwise `false`. |

## Example

```lua
if not textureControl:IsTextureLoaded() then
    return false
end
