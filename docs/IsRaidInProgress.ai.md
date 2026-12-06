+++
title = "IsRaidInProgress"
api_version = "101051"
category = "General"
+++

# IsRaidInProgress

Checks whether a raid is currently in progress.

## Signature

```lua
IsRaidInProgress()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inProgress | bool | `True` if a raid is in progress, otherwise `False`. |

## Example

```lua
if IsRaidInProgress() then
    print("Raid is active")
end
