+++
title = "DeclineActivityFindReplacementNotification"
api_version = "101051"
category = "General"
+++

# DeclineActivityFindReplacementNotification

Declines an LFG notification to find a replacement.

## Signature

```lua
DeclineActivityFindReplacementNotification()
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
elseif entryData.dataType == NOTIFICATIONS_LFG_FIND_REPLACEMENT_DATA then
    DeclineActivityFindReplacementNotification()
end
