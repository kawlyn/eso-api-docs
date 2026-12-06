+++
title = "IsInternalBuild"
api_version = "101051"
category = "General"
+++

# IsInternalBuild

Returns `true` if the game client is running an internal build, otherwise returns `false`.

## Signature

```lua
IsInternalBuild()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInternalBuild | bool | `true` if the game client is running an internal build, otherwise `false`. |

## Example

```lua
if IsInternalBuild() then
    print("Internal build detected")
end
