+++
title = "PrepareConsumeAttunableStationsMessage"
api_version = "101051"
category = "General"
+++

# PrepareConsumeAttunableStationsMessage

Prepares a message for consuming attunable stations.

## Signature

```lua
PrepareConsumeAttunableStationsMessage()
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
callback = function(dialog)
    PrepareConsumeAttunableStationsMessage()

    -- Add each item to the consume message
    local addedAllItems = true
    for _, item in ipairs(itemsToAdd) do
        -- item logic
    end
end
