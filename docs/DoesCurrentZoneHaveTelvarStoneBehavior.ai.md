+++
title = "DoesCurrentZoneHaveTelvarStoneBehavior"
api_version = "101051"
category = "General"
+++

# DoesCurrentZoneHaveTelvarStoneBehavior

Checks whether the current zone supports Telvar Stone behavior.

## Signature

```lua
DoesCurrentZoneHaveTelvarStoneBehavior()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| telvarBehaviorEnabled | bool | `true` if the current zone has Telvar Stone behavior, `false` otherwise. |

## Example

```lua
if DoesCurrentZoneHaveTelvarStoneBehavior() then
    -- Logic for Telvar Stone zones
else
    -- Logic for non-Telvar Stone zones
end
