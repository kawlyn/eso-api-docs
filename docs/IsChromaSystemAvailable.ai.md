+++
title = "IsChromaSystemAvailable"
api_version = "101051"
category = "General"
+++

# IsChromaSystemAvailable

Checks if the Chroma system is available in the current game client.

## Signature

```lua
IsChromaSystemAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| systemAvailable | bool | `true` if the Chroma system is available, `false` otherwise. |

## Example

```lua
if IsChromaSystemAvailable() then
    -- Initialize Chroma system components
end
