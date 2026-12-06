+++
title = "RequestAbandonPendingRumor"
api_version = "101051"
category = "General"
+++

# RequestAbandonPendingRumor

Requests the abandonment of a specific pending rumor.

## Signature

```lua
RequestAbandonPendingRumor(integer rumorId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rumorId | integer | The ID of the rumor to abandon. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestAbandonPendingRumor(dialog.data.rumorId)
