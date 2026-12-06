+++
title = "IsTamrielTomesEnabled"
api_version = "101051"
category = "General"
+++

# IsTamrielTomesEnabled

Checks whether the Tamriel Tomes feature is enabled.

## Signature

```lua
IsTamrielTomesEnabled()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEnabled | bool | True if Tamriel Tomes is enabled, false otherwise. |

## Example

```lua
if IsTamrielTomesEnabled() then
    print("Tamriel Tomes is enabled.")
else
    print("Tamriel Tomes is disabled.")
end
