+++
title = "IsSubmitFeedbackSupported"
api_version = "101051"
category = "General"
+++

# IsSubmitFeedbackSupported

Checks whether the game client supports submitting feedback to customer service.

## Signature

```lua
IsSubmitFeedbackSupported()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isSupported | bool | Returns true if feedback submission is supported, false otherwise. |

## Example

```lua
if IsSubmitFeedbackSupported() then
    -- Enable feedback feature
end
