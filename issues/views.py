import json
from django.http import JsonResponse
from issues.models import Reporter, Issue, CriticalIssue, LowPriorityIssue
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse

def sampleFucntion(request):
    message = {'message': "DevTrack API Working"}
    return JsonResponse (message)

@csrf_exempt
def reporters_view(request):

    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            reporter = Reporter (
                data['id'],
                data['name'],
                data['email'],
                data['team']
            )
            reporter.validate()

            with open ('reporters.json','r') as file:
                reporters = json.load(file)
            reporters.append(reporter.to_dict())

            with open ('reporters.json', 'w') as file:
                json.dump(reporters, file, indent =4)

            return JsonResponse (reporter.to_dict(), status=201)

        except  ValueError as e:
            return JsonResponse({
                'error': str (e)
            }, status= 400)

        except  KeyError as e:
            return JsonResponse({
                'Key': f"missing field: {e}"
            }, status= 400)

    elif request.method == 'GET':
        reporter_id = request.GET.get('id')

        with open ('reporters.json', 'r') as file:
            reporters = json.load(file)

        if reporter_id:
            for reporter in reporters:
                if reporter['id'] ==int(reporter_id):
                    return JsonResponse(reporter, status=200)
            return JsonResponse({
                "error": f"The reporter with {reporter_id} is not found"
            }, status = 400)

        return JsonResponse(reporters, safe =False, status =200)

    else:
        return JsonResponse({
            'error': 'Method not allowed'
        }, status = 400)


@csrf_exempt
def issues_view(request):

    if request.method == 'POST':
        try:
            data = json.loads(request.body)

            if data['priority'] == "critical":
                create_issue = CriticalIssue (
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            elif data['priority'] == "low":
                create_issue = LowPriorityIssue (
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            else:
                create_issue = Issue (
                    data['id'],
                    data['title'],
                    data['description'],
                    data['status'],
                    data['priority'],
                    data['reporter_id']
                )

            create_issue.validate()


            with open ('issues.json', 'r') as file:
                issues = json.load(file)

            issues.append(create_issue.to_dict())

            with open ('issues.json', 'w') as file:
                json.dump(issues, file , indent = 4)

            response_data = create_issue.to_dict()
            response_data['message'] = create_issue.describe()

            return JsonResponse(response_data, status = 200)

        except ValueError as e:
            return JsonResponse ({
                'error': str(e)
            }, status = 400)

        except KeyError as e:
            return JsonResponse ({
                'error': f"Missing Field: {str(2)}"
            }, status = 400)

    elif request.method == "GET":
        issue_id = request.GET.get('id')
        status = request.GET.get('status')

        with open ('issues.json', 'r') as file:
            issues = json.load(file)

        if issue_id:
            for issue in issues:
                if issue['id'] == int (issue_id):
                    return JsonResponse(issue, status = 200)

            return JsonResponse({
                'error': "issue not found"
            }, status = 400)
        
        if status:
            filter_response = []
            for issue in issues:
                if issue['status'] == status:
                    filter_response.append(issue)
            return JsonResponse (filter_response,safe=False, status = 200)

        return JsonResponse (issues, safe = False, status = 200)

    else:
        return JsonResponse({
             "error": "Method not allowed"
        }, status = 405)


