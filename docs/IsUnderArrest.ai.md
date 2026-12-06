+++
title = "IsUnderArrest"
api_version = "101051"
category = "General"
+++

# IsUnderArrest

Checks whether the player is currently under arrest.

## Signature

```lua
IsUnderArrest()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| beingArrested | bool | True if the player is under arrest, otherwise false. |

## Example

```lua
if IsUnderArrest() then
    PushActionLayerByName("SceneChangeInterceptLayer")
end
