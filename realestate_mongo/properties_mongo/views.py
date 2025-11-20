from django.shortcuts import render
from .models import Property, Agent

def property_list(request):
    properties = Property.objects()
    return render(request, "properties/property_list.html", {"properties": properties})


def property_detail(request, id):
    property_obj = Property.objects(id=id).first()
    return render(request, "properties/property_detail.html", {"property": property_obj})


def agent_detail(request, id):
    agent = Agent.objects(id=id).first()
    properties = Property.objects(agent=agent)
    return render(request, "properties/agent_detail.html", {
        "agent": agent,
        "properties": properties
    })
