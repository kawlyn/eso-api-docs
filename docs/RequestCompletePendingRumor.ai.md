+++
title = "RequestCompletePendingRumor"
api_version = "101051"
category = "General"
+++

# RequestCompletePendingRumor

Requests the completion of a pending rumor using the specified rumor ending ID.

## Signature

```lua
RequestCompletePendingRumor(*integer* _rumorEndingId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorEndingId | integer | The ID of the rumor ending to complete. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestCompletePendingRumor(dialog.data.rumorEnding)
