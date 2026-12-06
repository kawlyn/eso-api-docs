+++
title = "IsSystemUsingHDR"
api_version = "101051"
category = "General"
+++

# IsSystemUsingHDR

Checks if the system is currently using High Dynamic Range (HDR) mode.

## Signature

```lua
IsSystemUsingHDR()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| usesHDR | bool | Indicates whether the system is using HDR. |

## Example

```lua
if IsSystemUsingHDR() then
    -- Logic for when HDR is active
end
