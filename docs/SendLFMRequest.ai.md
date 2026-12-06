+++
title = "SendLFMRequest"
api_version = "101051"
category = "General"
+++

# SendLFMRequest

Sends a Looking for More (LFM) request when an LFM prompt is accepted.

## Signature

```lua
SendLFMRequest()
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
function ActivityFinderRoot_Manager:HandleLFMPromptResponse(accept)
    if accept then
        SendLFMRequest()
    end
end
