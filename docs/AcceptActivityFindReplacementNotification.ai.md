+++
title = "AcceptActivityFindReplacementNotification"
api_version = "101051"
category = "General"
+++

# AcceptActivityFindReplacementNotification

Accepts an LFG find replacement notification request.

## Signature

```lua
AcceptActivityFindReplacementNotification()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_LFGUpdateProvider:Accept(entryData)
    if entryData.dataType == NOTIFICATIONS_LFG_READY_CHECK_DATA then
        AcceptLFGReadyCheckNotification()
    elseif entryData.dataType == NOTIFICATIONS_LFG_FIND_REPLACEMENT_DATA then
        AcceptActivityFindReplacementNotification()
    end
end
