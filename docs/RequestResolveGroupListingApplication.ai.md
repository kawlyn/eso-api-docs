+++
title = "RequestResolveGroupListingApplication"
api_version = "101051"
category = "Group & Instance"
+++

# RequestResolveGroupListingApplication

Initiates a request to resolve a group listing application by either approving, rejecting, or rescinding it.

## Signature

```lua
RequestResolveGroupListingApplication(*[ResolveGroupListingApplicationRequest|#ResolveGroupListingApplicationRequest]* _requestType_, *id64:nilable* _applicantCharId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| requestType | [ResolveGroupListingApplicationRequest|#ResolveGroupListingApplicationRequest] | The type of action to perform on the application. |
| applicantCharId | id64:nilable | The character ID of the applicant. This parameter is optional. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Approve an application
RequestResolveGroupListingApplication(RESOLVE_GROUP_LISTING_APPLICATION_REQUEST_APPROVE, 123456789012345678)

-- Rescind an application
RequestResolveGroupListingApplication(RESOLVE_GROUP_LISTING_APPLICATION_REQUEST_RESCIND)
